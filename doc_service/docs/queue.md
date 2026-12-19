# Asynchronous extraction (Celery + Redis)

Optional, off by default. The specification asks for asynchronous Celery + Redis processing
of OCR and extraction, and for CPU work run as limited asynchronous tasks on the 16 GB machine.
`rag_service` already queues its ingestion the same way. `doc_service` keeps its synchronous
endpoint (simple to call, enough for the demo's volumes) and adds a queued one, for callers
that should not wait on OCR. Why both: [decisions/integration_points.md](decisions/integration_points.md).

## How it works

```
caller ── POST /documents/extract/async ──> API ── task (Redis db 2) ──> worker
   │                                         │                            │
   │ <── 202 {status: queued} ───────────────┘                            │ same extraction as
   │                                                                      │ POST /documents/extract
   ├── GET /documents/{id}/status ──> queued / running / completed / failed (Redis db 3)
   └── GET /documents/{id} ─────────> result, read from MinIO where the worker stored it
```

- The worker runs `service.extract_and_store`, **the same function as the synchronous
  endpoint**: same result, same stored record, same masking, same log line. Checked on the demo
  set with an API process and a worker process: result and page text identical to the
  synchronous endpoint.
- One task per document id; its task id is `doc-service-extract-{document_id}`, so the status
  is asked by document id.
- Before the file is sent, the API writes a `QUEUED` state with the file's SHA-256. Hence:
  - an id never sent is unknown (`404`), not "pending";
  - the same file sent again while queued or running is not sent twice (`202` with its
    current status);
  - another file under that id is refused (`409 document_id_conflict`), as with a stored one.
- A file already stored under the id answers `200 completed` at once, without a task.
- A **failed** extraction is queued again when sent again (the cause may have passed, e.g. the
  storage).
- If the send to Redis fails, the `QUEUED` state is removed and the answer is
  `503 queue_unavailable`: nothing waits for a task that does not exist.

## Endpoints

| Method and path | Answer |
|---|---|
| `POST /documents/extract/async` | Same form as `POST /documents/extract` (`file`, optional `document_id`). `202` with the status (`queued`, or `running` if already taken); `200` when already `completed` (or `failed`, or finished at once in eager mode) |
| `GET /documents/{document_id}/status` | `{document_id, task_id, status, error_code, message}`; `404 document_not_found` if never sent (or expired, see below) |
| `GET /documents/{document_id}` | The result, once `completed` (unchanged) |

`status`:

| Value | Meaning |
|---|---|
| `queued` | Waiting for a worker (stays so while no worker runs) |
| `running` | A worker is extracting it |
| `completed` | The result is stored: read it with `GET /documents/{id}`. Also answered for a document extracted by the synchronous endpoint |
| `failed` | `error_code` is the code the synchronous endpoint would have returned (`invalid_pdf`, `encrypted_pdf`, `empty_pdf`, `too_many_pages`, `ocr_failed`, `document_id_conflict`, `storage_unavailable`), or `internal_error` (details in the worker log only) |

```python
import time
import httpx

base = "http://127.0.0.1:8001"
with open("invoice_001.pdf", "rb") as pdf:
    sent = httpx.post(
        f"{base}/documents/extract/async",
        files={"file": ("invoice_001.pdf", pdf, "application/pdf")},
        data={"document_id": "DOC-INV-0001"},
        timeout=30,
    ).json()
while sent["status"] in ("queued", "running"):
    time.sleep(0.5)
    sent = httpx.get(f"{base}/documents/DOC-INV-0001/status", timeout=10).json()
if sent["status"] == "completed":
    result = httpx.get(f"{base}/documents/DOC-INV-0001", timeout=10).json()
```

Errors specific to the queue:

| HTTP | `error_code` | When |
|---|---|---|
| 503 | `queue_disabled` | `POST .../async` while the service runs without the queue |
| 503 | `queue_unavailable` | Redis cannot be reached (answered within about 4 s, not retried for long) |

## Settings

| Environment variable | Default | Meaning |
|---|---|---|
| `DOC_SERVICE_QUEUE` | `off` | `celery` to accept `POST /documents/extract/async` |
| `DOC_SERVICE_CELERY_BROKER_URL` | `redis://localhost:6379/2` | Where tasks wait. Databases 0 and 1 of the compose's Redis are `rag_service`'s |
| `DOC_SERVICE_CELERY_RESULT_BACKEND` | `redis://localhost:6379/3` | Where task states are kept (one day) |
| `DOC_SERVICE_CELERY_EAGER` | `false` | `true`: each queued extraction runs at once in the API process, without Redis or worker; states kept in that process's memory (5,000 at most). For tests and a demo on one machine |

Both URLs must be `redis://` or `rediss://` and are never logged (they may hold a password).
Without eager mode, `DOC_SERVICE_QUEUE=celery` requires `DOC_SERVICE_STORAGE=minio`: the worker
stores the result where the API reads it. The service refuses to start otherwise.

The worker reads the same `DOC_SERVICE_*` variables as the API (storage, masking, local model).

## Run it

```powershell
docker compose up -d redis minio
$env:DOC_SERVICE_MINIO_ACCESS_KEY = '...'; $env:DOC_SERVICE_MINIO_SECRET_KEY = '...'
powershell -ExecutionPolicy Bypass -File doc_service\scripts\run-doc-service.ps1 -Queue
```

In a second terminal, with the same variables:

```powershell
powershell -ExecutionPolicy Bypass -File doc_service\scripts\run-doc-worker.ps1
```

which runs:

```powershell
celery -A doc_service.app.worker:celery_app worker --pool solo --concurrency 1 -Q doc_service
```

- **One extraction at a time per worker** (`--pool solo`): OCR uses the CPU fully, and the
  machine also runs `rag_service`, PostgreSQL, Ollama and the frontend in 16 GB. Celery's
  process pool is not supported on Windows anyway. More throughput means more workers, each
  loading its own OCR and masking models: measure the memory on the target machine before
  adding one.
- The worker loads the masking models (and the OCR engine, on the first scan) during its first
  task: 5.9 s for the first demo document against 0.05 s for the next ones. They are then
  reused.
- Queue `doc_service`, apart from `rag_service`'s: a `rag_service` worker never takes a
  document, and the reverse.
- Smoke test through the queue: `smoke-doc-service.ps1 -Async`.

## Reliability

- A task is acknowledged only when finished (`acks_late`): if the worker dies during an
  extraction, Redis gives the task to the next worker. Running it twice is harmless: the first
  stored result is kept.
- A worker takes one task at a time from Redis (`prefetch 1`), so tasks are not held by a busy
  worker.
- Task states expire after one day. The result itself stays in MinIO until deleted
  ([storage.md](storage.md)); after a day its status is still `completed` (read from the
  storage), but a `failed` state is forgotten (`404`).

## Privacy

- The PDF travels through Redis (base64 in the task message, at most
  `DOC_SERVICE_MAX_UPLOAD_MB`, 20 MB by default) and stays there until a worker takes it. The
  compose's Redis listens on `127.0.0.1` only. Outside one machine, use `rediss://` and a
  password.
- Logs and monitoring tools see the task as `('DOC-INV-0001', '<pdf, N bytes>')`, never the
  file (checked on a real message in Redis). Task results hold only a status and an error
  code.
- The correspondence tables of masked values ([privacy.md](privacy.md)) are kept in the
  **worker's** memory for documents it extracted, not in the API's.

## Tests

- `tests/test_queue.py`: endpoints, states, conflicts, failures, resend after a failure,
  unreachable Redis, settings, service key, with Celery in eager mode.
- `test_real_redis_and_worker` (marker `integration`): a real Redis and a worker thread, two
  documents (one valid, one not a PDF) going from `queued` to `completed` / `failed`. Run with
  `docker compose up -d redis` then `python -m pytest -m integration tests/test_queue.py`
  (databases 14 and 15; `DOC_SERVICE_TEST_REDIS_URL` to use another server).

Checked on 4 December 2026 (Windows 11, Celery 5.7, Redis 7 from the compose, MinIO): an API
process and a worker process, the three demo documents and a file that is not a PDF:
`queued → running → completed` (first document, which loads the models) and
`queued → completed` for the others, `failed / invalid_pdf` for the bad file, `409` for another
file under a busy id, all statuses final within 8 s.

## Limits

- No cancel endpoint, no progress percentage.
- Status by polling only: no callback or notification to the caller.
- The time to wait is not bounded by the service: a document stays `queued` while no worker
  runs.
