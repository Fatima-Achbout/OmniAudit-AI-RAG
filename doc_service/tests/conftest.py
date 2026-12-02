import sys
from pathlib import Path

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))


@pytest.fixture
def samples_dir() -> Path:
    return _REPO_ROOT / "doc_service" / "data" / "samples"


@pytest.fixture
def client():
    from fastapi.testclient import TestClient

    from doc_service.app.main import create_app

    return TestClient(create_app())
