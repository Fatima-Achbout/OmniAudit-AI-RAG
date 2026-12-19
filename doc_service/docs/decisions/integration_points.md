# Decision note: integration points (step 10)

Status: decided for `doc_service` on 4 December 2026, to be confirmed by the team. These were
the open points of [integration.md](../integration.md), now its "Integration decisions". Each
decision keeps
what the other services already do unless the specification asks for something else, and
leaves the other services' code unchanged.

## 1. Accuracy target (95 % of mandatory fields)

**Kept, and measured as before**: frozen test set, run once, raw output published
([evaluation.md](../evaluation.md)). The target is not met yet. Set 5: 84.5 %, with two
measured causes, titles of documents that the classification did not know and header labels
that the dictionaries did not know. Both were then addressed and measured on set 6, frozen
before: **70.9 % with the rules of its freeze, 84.2 % with the changed rules** (types 26 → 33
of 38, header fields 55.5 % → 73.2 %). What is left is listed there (invoices titled by their
kind of service, party headings and totals labels not known, a line-number column beside a
wrapped description). Lowering the target would hide these, so it is kept.

## 2. Document ids

**Unchanged**: the caller's `document_id` (`^[A-Za-z0-9_-]{1,64}$`), or `doc-` + 16 hex
characters of the file's SHA-256.

- Same format as `contract_id` in `rag_service`: one rule for the whole platform.
- The same file always gets the same id, so sending it again is harmless, and another file
  under a used id is refused (`409`): a result is never silently replaced.
- The backend (Engineer 3's side) can use its own ids, e.g. `INV-2026-0042`, whenever it has
  them.

## 3. Supplier id

**`doc_service` gives the supplier's printed name and tax id (ICE)**; the audit service maps
them to its supplier ids (`SUP-001`).

- A document never prints the platform's internal supplier id. Inventing it in the extraction
  would mean holding the supplier reference data in two services.
- The ICE is the stable identifier printed on Moroccan invoices: the natural key for the
  mapping.

## 4. Synchronous calls or a queue

**Both**: the synchronous `POST /documents/extract` stays; an optional Celery + Redis mode
adds `POST /documents/extract/async` and `GET /documents/{id}/status`
([queue.md](../queue.md)).

- The specification asks for asynchronous Celery + Redis processing of OCR and extraction, for
  CPU work run as asynchronous tasks with limited concurrent workers on the 16 GB machine, and
  for a status flow in the API: the status endpoint gives it.
- `rag_service` queues its ingestion the same way (Celery, Redis, eager mode for tests), so
  the team runs one kind of infrastructure.
- The synchronous endpoint stays because a native page takes about 0.1 s: waiting on a queue
  would only add latency, and the demo and the tests need no Redis.
- Separate Redis databases (2 and 3) and a separate queue (`doc_service`): the two services'
  tasks never mix.
- One extraction at a time per worker: OCR uses the CPU fully and the machine is shared.
- Feasibility checked on this machine: two processes (API and worker), Redis and MinIO from
  the compose, the demo set and a broken file, all statuses final within 8 s.

## 5. Authentication between services

**Optional service key**: `DOC_SERVICE_API_KEY` set → every `/documents` endpoint asks for the
`X-API-Key` header (`401 unauthorized` otherwise); empty (default) → no key, as in
`rag_service` ([api.md](../api.md)).

- Users, roles (administrator, analyst, approver) and access to cases are required by the
  specification (§6.2) and belong to the API layer, i.e. the backend; `doc_service` is called
  by the backend only, never by a browser. A shared key between services is enough to
  keep anything else on the network from sending files or reading results.
- Off by default so that the demo on one machine and `rag_service`'s calls keep working without
  change.
- At least 16 characters, compared in constant time, read from the environment only, never
  logged. `/health` stays open for monitoring.

## 6. Masked text in citations

**Accepted**: a contract passage quoted by `rag_service` shows `<PERSON_1>` rather than the
name.

- The masking is what makes it acceptable to send page text to another service and to the
  local model ([privacy.md](../privacy.md)).
- The reviewer has the original PDF and the page number (evidence) to read the passage in full.

## 7. Shared GPU (4 GB)

**The local-model fallback of `doc_service` stays off by default.**

- `rag_service`'s answers and `doc_service`'s fallback use the same Ollama, which generates
  one answer at a time on the 4 GB GPU: both on would make each wait for the other.
- The fallback brought +36 mandatory fields on set 4, with every value flagged `uncertain`
  ([assist.md](../assist.md)). It can be turned on for a run where the GPU is free.

## What other services need to do

- Engineer 3 (audit): map the ICE to supplier ids; send `X-API-Key` when the key is set;
  choose the synchronous or the queued endpoint.
- Engineer 2 (`rag_service`): send `X-API-Key` to `GET /documents/{id}/pages` when the key is
  set. Nothing else changes.
