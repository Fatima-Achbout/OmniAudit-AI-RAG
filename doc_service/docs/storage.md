# Result storage (step 9b)

The specification asks to keep the PDFs with a processing id (§1.3) in a local MinIO, for
"original PDFs and redacted versions" (§5), with secrets out of Git, a retention period and a
deletion procedure (§6.2), and integration tests between the API and the storage (§8.1).

## Two stores

| `DOC_SERVICE_STORAGE` | Kept | Lifetime |
|---|---|---|
| `memory` (default) | result and page text | until the service stops; the oldest dropped beyond `DOC_SERVICE_STORE_SIZE` |
| `minio` | original PDF, result and page text | until deleted (no size bound, no automatic expiry) |

The memory store stays the default so that the service, its tests and a demo run without a
server. Both answer the API the same way (same id rules, same file again, conflict, withheld
text); the tests run the API on both.

## What MinIO holds

One prefix per document in the service's bucket (`DOC_SERVICE_MINIO_BUCKET`, default
`doc-service`, created on the first write):

| Object | Content |
|---|---|
| `documents/{document_id}/original.pdf` | the file as received (`application/pdf`) |
| `documents/{document_id}/record.json` | `{"format": 1, "sha256", "result", "pages"}`: hash of the file, the extraction result returned by `GET /documents/{id}`, and the page text returned by `GET /documents/{id}/pages` (personal data masked), or `null` when masking could not run |

- The record is written **after** the original: a document exists once its record does. If
  the second write fails, the request answers 503, nothing is returned for the id, and the same
  request can be sent again.
- A record is checked when read (schema, hash format, the id it names). A record that does not
  pass answers 503; the log says which document, never what the record holds.
- Same id, same file: the stored result is returned without reading the file again, also after
  a restart. Same id, another file: 409, the stored file is kept.

### Personal data in the bucket

| Data | In MinIO | Why |
|---|---|---|
| Original PDF | yes, as received (not masked) | asked by the specification (§1.3, §5), for the reviewer's PDF view; no endpoint serves it yet |
| Extracted fields | yes, not masked | audit data (party names, tax ids, amounts), as in the API |
| Page text | **masked only** | the text other services and the model read |
| Correspondence table of masked values | **never** | kept in the service's memory only ([privacy.md](privacy.md)); lost on restart |

`DOC_SERVICE_PII_MASKING=false` (local debugging) is refused at start with
`DOC_SERVICE_STORAGE=minio`, so unmasked page text is never stored.

## Settings

| Environment variable | Default | Meaning |
|---|---|---|
| `DOC_SERVICE_STORAGE` | `memory` | `memory` or `minio` |
| `DOC_SERVICE_MINIO_ENDPOINT` | `localhost:9000` | `host:port`, no scheme |
| `DOC_SERVICE_MINIO_BUCKET` | `doc-service` | S3 bucket name rules (3 to 63 characters: lower case, digits, `.`, `-`) |
| `DOC_SERVICE_MINIO_SECURE` | `false` | HTTPS to MinIO; a warning is logged at start when it is off and the endpoint is not the local machine |
| `DOC_SERVICE_MINIO_ACCESS_KEY` | none | required with `minio`; never logged, hidden from the settings' `repr` |
| `DOC_SERVICE_MINIO_SECRET_KEY` | none | same |

A missing or invalid value stops the service at start with a message naming the variable. The
service does not contact MinIO at start: an unreachable server shows on the first request.

### Local run with the repository's MinIO

The repository's `docker-compose.yml` starts a MinIO on `127.0.0.1:9000` (local development
credentials in that file; use other credentials anywhere else):

```powershell
docker compose up -d minio
```

```powershell
$env:DOC_SERVICE_STORAGE = "minio"; $env:DOC_SERVICE_MINIO_ACCESS_KEY = "<user>"; $env:DOC_SERVICE_MINIO_SECRET_KEY = "<password>"
```

```powershell
uvicorn doc_service.app.main:app --port 8001
```

The same bucket can live next to `rag_service`'s `contracts` bucket on that server.

## Errors

Any storage failure (server unreachable, credentials refused, record unreadable) answers
`503 storage_unavailable` with the document id, on the three endpoints. The client gives up
within seconds (5 s to connect, 30 s to read, 2 retries) instead of the MinIO client's default
of five minutes. The log line names the operation, the document and the error class or S3 code
(`MinIO read failed for DOC-1: S3Error AccessDenied`): no URL, no credentials, no content.

## Retention and deletion

- **Retention**: documents are kept until deleted. The period is the organisation's decision
  (specification §6.3: legal basis, purposes and durations to be set by the competent
  organisation); the service sets none.
- **Deletion procedure**, for one or several documents:

  ```powershell
  python -m doc_service.tools.delete_document DOC-ID
  ```

  It reads the same environment variables as the service and removes the record, then the
  original PDF (`deleted`, `not found` or `failed` per id; exit code 1 if any failed). It also
  removes an original PDF left without record by a failed write. Then **restart the service** (and its worker, with the queue):
  the correspondence table of the deleted document lives in the running service's memory (and
  the worker's, with the queue) until a restart or until newer documents push it out.
- Bucket versioning must stay off (MinIO's default): with versioning, deleted objects remain as
  older versions.

## Security

- Credentials come from the environment only; they are not in Git, not logged, not in error
  messages (tested). Prefer a MinIO user limited to the service's bucket over the root account.
- Transport: `DOC_SERVICE_MINIO_SECURE=true` (TLS, certificates checked) whenever MinIO is not on
  the same machine.
- Encryption at rest is not configured by the service (MinIO server-side encryption needs a key
  management service): disk encryption, as the specification plans (§6.2), covers the bucket.
- No delete or listing endpoint: the optional service key ([api.md](api.md)) identifies a
  calling service, not a user allowed to delete; deletion is an operator's command.

## Tests

- `tests/test_storage.py`: the store on an in-memory stand-in of the MinIO client with S3
  semantics (missing bucket and key errors, removal of a missing key succeeds): restart, layout,
  masked text only, write order, put-if-absent and serialised writes, failures of every call,
  unreadable records, deletion, settings. A mutation run (41 deliberate faults in the storage
  code, settings and tool) is caught by these tests.
- Marked `integration`, against a real server configured by the environment above:

  ```powershell
  python -m pytest doc_service/tests/test_storage.py -m integration
  ```

  Round trip through the API with a restart, original PDF read back, conflict, deletion, wrong
  credentials. Each run uses a new `TEST-...` id and deletes it. Set these variables for this
  run only: other tests expect the default settings.

Checked on the repository's MinIO (`bitnamilegacy/minio:latest`, server
`DEVELOPMENT.2025-05-24T17-08-30Z`), 4 December 2026:

- both integration tests pass;
- the stand-in's S3 semantics match the server: missing bucket (`NoSuchBucket` on read, stat and
  remove), missing key (`NoSuchKey` on read and stat, removal succeeds), bucket created twice
  (`BucketAlreadyOwnedByYou`); versioning off on the bucket;
- the deletion command: `not found` for an absent id, `invalid id` for `bad/id`, and with a
  wrong secret `failed: MinIO read failed for ...: S3Error SignatureDoesNotMatch` (exit code 1,
  no secret printed).

## Measured times

In-process API calls (FastAPI test client), Windows laptop, MinIO in Docker on the same
machine, the three native sample PDFs (1 page), 15 documents per store, models already loaded:

| Call | Memory store | MinIO store |
|---|---|---|
| `POST /documents/extract`, new document | median 55 ms (max 85) | median 66 ms (max 88) |
| `GET /documents/{id}` | median 6 ms (max 8) | median 7 ms (max 18) |
| `GET /documents/{id}/pages` | median 5 ms (max 8) | median 7 ms (max 16) |
| `POST` again, same file | median 5 ms (max 8) | median 9 ms (max 14) |

MinIO adds about 10 ms per extraction (two writes) and a few milliseconds per read: each read
fetches the record from MinIO, there is no cache.

## Limits

- One service instance per bucket: writes for one id are serialised inside the process, but the
  MinIO client offers no conditional write, so two instances could both store a file under a new
  id.
- Not transactional: a failure between the two writes leaves an original PDF without record
  (replaced by the next extraction under that id, or removed by the deletion tool).
- The correspondence table of masked values is not persisted: after a restart, stored page text
  cannot be re-identified (by design until a separate, protected store is decided).
- No automatic expiry, no listing, no versions of a result: a document is written once and only
  deleted.
