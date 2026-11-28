import os
import sys
from pathlib import Path

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))


@pytest.fixture
def repo_root() -> Path:
    return _REPO_ROOT


@pytest.fixture
def samples_dir() -> Path:
    return _REPO_ROOT / "rag_service" / "data" / "samples"


@pytest.fixture
def settings_factory():
    from rag_service.app.config import Settings

    def _make(**overrides):
        env = dict(os.environ)
        for key, value in overrides.items():
            env[key] = str(value)
        return Settings.from_env(env)

    return _make
