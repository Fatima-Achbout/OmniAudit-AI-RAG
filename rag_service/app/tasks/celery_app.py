"""Celery application. ``eager_mode()`` is the single way tests run tasks without Redis."""

from contextlib import contextmanager
from typing import Iterator

from celery import Celery

from rag_service.app.config import Settings, get_settings


def make_celery(settings: Settings) -> Celery:
    app = Celery(
        "rag_service",
        broker=settings.CELERY_BROKER_URL,
        backend=settings.CELERY_RESULT_BACKEND,
    )
    app.conf.task_always_eager = settings.CELERY_TASK_ALWAYS_EAGER
    app.conf.task_eager_propagates = settings.CELERY_TASK_ALWAYS_EAGER
    app.conf.task_serializer = "json"
    app.conf.result_serializer = "json"
    app.conf.accept_content = ["json"]
    return app


celery_app = make_celery(get_settings())


_EAGER_KEYS = ("task_always_eager", "task_eager_propagates", "broker_url", "broker_write_url", "result_backend")


@contextmanager
def eager_mode() -> Iterator[Celery]:
    """Run tasks in-process on ``celery_app`` (no Redis); restore everything on exit.

    Even when eager, Celery builds a producer pool and a result backend for
    ``apply_async``; with the Redis URLs that would import the Redis client. Inside
    this context the broker is the in-memory transport and the result backend the
    in-memory cache; the app's cached pool and backend are set aside and restored.
    """
    conf = celery_app.conf
    amqp = celery_app.amqp
    previous = {key: conf.get(key) for key in _EAGER_KEYS}
    previous_pool = amqp._producer_pool
    previous_backend = (celery_app._backend_cache, getattr(celery_app._local, "backend", None))
    amqp._producer_pool = None
    celery_app._backend_cache = None
    celery_app._local.backend = None
    conf.task_always_eager = True
    conf.task_eager_propagates = True
    conf.broker_url = "memory://"
    conf.broker_write_url = None
    conf.result_backend = "cache+memory://"
    try:
        yield celery_app
    finally:
        amqp._producer_pool = previous_pool
        celery_app._backend_cache, celery_app._local.backend = previous_backend
        for key, value in previous.items():
            setattr(conf, key, value)




