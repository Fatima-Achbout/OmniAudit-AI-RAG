import logging
import sys
from pathlib import Path

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))


@pytest.fixture(autouse=True)
def _propagate_service_logs(monkeypatch):
    """Keep doc_service logs propagating to root so pytest caplog captures them."""
    from doc_service.app import components, main

    orig = components.configure_logging

    def _configure_with_propagate() -> None:
        orig()
        logging.getLogger("doc_service").propagate = True

    monkeypatch.setattr(components, "configure_logging", _configure_with_propagate)
    monkeypatch.setattr(main, "configure_logging", _configure_with_propagate)
    logging.getLogger("doc_service").propagate = True


@pytest.fixture
def samples_dir() -> Path:
    return _REPO_ROOT / "doc_service" / "data" / "samples"


@pytest.fixture
def client():
    from fastapi.testclient import TestClient

    from doc_service.app.main import create_app

    return TestClient(create_app())
