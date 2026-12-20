"""Base SQLite éphémère avec le même espace de noms que PostgreSQL."""

import secrets
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, event
from sqlalchemy.pool import StaticPool

from platform_api.seed import seed


@pytest.fixture
def migrate():
    def run(conn, target="head"):
        cfg = Config(str(Path(__file__).parents[1] / "alembic.ini"))
        cfg.attributes["connection"] = conn
        if target == "base":
            command.downgrade(cfg, target)
        else:
            command.upgrade(cfg, target)

    return run


@pytest.fixture
def engine(migrate):
    db = create_engine(
        "sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False}
    )

    @event.listens_for(db, "connect")
    def configure(conn, record):
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("ATTACH DATABASE ':memory:' AS platform")

    with db.begin() as conn:
        migrate(conn)
    yield db
    db.dispose()


@pytest.fixture
def seeded(engine, monkeypatch):
    monkeypatch.setenv("PLATFORM_SEED_PASSWORD", secrets.token_urlsafe())
    monkeypatch.setenv("PLATFORM_JWT_SECRET", secrets.token_urlsafe(48))
    seed(engine)
    return engine
