"""Delete stored documents from MinIO: the deletion procedure of docs/storage.md.

    python -m doc_service.tools.delete_document DOC-ID [DOC-ID ...]

Reads the same environment variables as the service (``DOC_SERVICE_STORAGE=minio`` and the
``DOC_SERVICE_MINIO_*`` settings). Removes each document's result, masked page text and
original PDF. Exit code 0 when every id was deleted or absent, 1 otherwise.
"""

import argparse
import re
import sys
from collections.abc import Sequence

from doc_service.app.api.routes import DOCUMENT_ID_PATTERN
from doc_service.app.config import Settings
from doc_service.app.minio_store import MinioStore
from doc_service.app.store import DocumentStore, StorageError


def delete_documents(store: DocumentStore, document_ids: Sequence[str]) -> int:
    failed = 0
    for document_id in document_ids:
        if re.fullmatch(DOCUMENT_ID_PATTERN, document_id) is None:
            print(f"invalid id: {document_id!r}")
            failed += 1
            continue
        try:
            deleted = store.delete(document_id)
        except StorageError as exc:
            print(f"failed: {exc}")
            failed += 1
            continue
        print(f"{'deleted' if deleted else 'not found'}: {document_id}")
    return 1 if failed else 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("document_ids", nargs="+", metavar="DOC-ID")
    args = parser.parse_args(argv)
    settings = Settings.from_env()
    if settings.storage != "minio":
        print("DOC_SERVICE_STORAGE is not minio: results are in memory, nothing to delete here")
        return 1
    return delete_documents(MinioStore.from_settings(settings), args.document_ids)


if __name__ == "__main__":
    sys.exit(main())
