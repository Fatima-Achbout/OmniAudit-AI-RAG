"""Celery worker of the asynchronous extraction.

Started from the repository root, with the same ``DOC_SERVICE_*`` environment as the API
(``DOC_SERVICE_QUEUE=celery``, MinIO storage)::

    celery -A doc_service.app.worker:celery_app worker --pool solo --concurrency 1 -Q doc_service

One extraction at a time per worker (``--pool solo``): OCR uses the CPU fully and the machine has
16 GB of RAM; on Windows, Celery's default process pool is not supported anyway. The parts of
the service (OCR engine, masking models, storage, local model) are built on the first task and
reused; the correspondence tables of masked values stay in the worker process.
"""

from doc_service.app.components import Components, build_components, configure_logging
from doc_service.app.config import Settings
from doc_service.app.jobs import make_celery

settings = Settings.from_env()
if settings.queue != "celery" or settings.celery_eager:
    raise RuntimeError(
        "the worker needs DOC_SERVICE_QUEUE=celery and DOC_SERVICE_CELERY_EAGER=false"
    )
configure_logging()

_components: Components | None = None


def _worker_components() -> Components:
    global _components
    if _components is None:
        _components = build_components(settings)
    return _components


celery_app = make_celery(settings, _worker_components)
