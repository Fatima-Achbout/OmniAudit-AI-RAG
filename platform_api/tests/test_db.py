import os

import pytest
import sqlalchemy as sa
from sqlalchemy.orm import Session

from platform_api.db import database
from platform_api.models import (
    AuditLog,
    Base,
    Decision,
    Dossier,
    Report,
    Role,
    Statut,
    User,
)
from platform_api.security import dossiers_visibles, verify_password
from platform_api.seed import seed


def test_migration(engine, migrate):
    with engine.begin() as conn:
        inspector = sa.inspect(conn)
        for table in Base.metadata.sorted_tables:
            assert {
                c["name"] for c in inspector.get_columns(table.name, schema="platform")
            } == set(table.columns.keys())
        migrate(conn, "base")
        assert sa.inspect(conn).get_table_names(schema="platform") == []
        migrate(conn)


def test_configuration(monkeypatch, engine):
    monkeypatch.delenv("PLATFORM_DATABASE_URL", raising=False)
    with pytest.raises(RuntimeError, match="PLATFORM_DATABASE_URL"):
        database()
    monkeypatch.setenv("PLATFORM_DATABASE_URL", "sqlite://")
    with pytest.raises(RuntimeError, match="PostgreSQL"):
        database()
    monkeypatch.delenv("PLATFORM_SEED_PASSWORD", raising=False)
    with pytest.raises(RuntimeError, match="PLATFORM_SEED_PASSWORD"):
        seed(engine)
    monkeypatch.setenv("PLATFORM_SEED_PASSWORD", os.urandom(513).hex())
    with pytest.raises(RuntimeError, match="1024"):
        seed(engine)


def test_seed(seeded, monkeypatch):
    with Session(seeded) as db:
        users = db.scalars(sa.select(User)).all()
        assert len(users) == 3
        assert {u.role for u in users} == set(Role)
        hashes = {u.password_hash for u in users}
        assert len(hashes) == 3
        for u in users:
            assert u.active and u.password_hash.startswith("$argon2id$")
            assert verify_password(
                u.password_hash, os.environ["PLATFORM_SEED_PASSWORD"]
            )
    monkeypatch.setenv("PLATFORM_SEED_PASSWORD", os.urandom(32).hex())
    seed(seeded)
    with Session(seeded) as db:
        assert set(db.scalars(sa.select(User.password_hash))) == hashes


def test_acces_dossiers(seeded):
    with Session(seeded) as db:
        users = {u.role: u for u in db.scalars(sa.select(User))}
        a, b, c = (users[r] for r in Role)
        db.add_all(
            [
                Dossier(fournisseur="A", auteur_id=a.id, affectation_id=b.id),
                Dossier(fournisseur="B", auteur_id=a.id),
                Dossier(fournisseur="C", auteur_id=c.id),
            ]
        )
        for user, expected in [(a, {"A", "B"}), (b, {"A"}), (c, {"A", "B", "C"})]:
            assert (
                set(
                    db.scalars(
                        sa.select(Dossier.fournisseur).where(dossiers_visibles(user))
                    )
                )
                == expected
            )
        assert set(db.scalars(sa.select(Dossier.statut))) == {Statut.TRAITER}


@pytest.mark.parametrize(
    "motif,version,key", [("   ", 1, "a"), ("validé", 2, "a"), ("validé", 1, "unique")]
)
def test_integrite_decisions(engine, motif, version, key):
    with Session(engine) as db:
        u = User(email="test@local", role=Role.ADMIN, password_hash="inutilisable")
        db.add(u)
        db.flush()
        d = Dossier(fournisseur="A", auteur_id=u.id)
        db.add(d)
        db.flush()
        db.add(
            Report(
                dossier_id=d.id,
                version=1,
                rapport={},
                model="local",
                rules_version="v1",
            )
        )
        db.flush()

        def decision(m, v, k):
            return Decision(
                dossier_id=d.id,
                user_id=u.id,
                decision="approuver",
                motif=m,
                report_version=v,
                idempotency_key=k,
            )

        db.add(decision("validé", 1, "unique"))
        db.flush()
        db.add(decision(motif, version, key))
        with pytest.raises(sa.exc.IntegrityError):
            db.flush()


@pytest.mark.integration
@pytest.mark.skipif(
    not os.getenv("PLATFORM_DATABASE_URL"), reason="PLATFORM_DATABASE_URL absente"
)
def test_postgres(migrate):
    engine = database()
    with engine.connect() as conn:
        # PostgreSQL annule également le DDL à la sortie de la connexion.
        conn.begin()
        migrate(conn)
        tables = set(sa.inspect(conn).get_table_names(schema="platform"))
        assert {t.name for t in Base.metadata.sorted_tables} | {
            "alembic_version"
        } <= tables
        uid = conn.scalar(
            sa.insert(User)
            .values(
                email=os.urandom(16).hex() + "@local",
                role=Role.ADMIN,
                password_hash="inutilisable",
            )
            .returning(User.id)
        )
        log_id = conn.scalar(
            sa.insert(AuditLog)
            .values(user_id=uid, action="test", cible=uid)
            .returning(AuditLog.id)
        )
        for statement in (
            sa.delete(AuditLog),
            sa.update(AuditLog).values(action="modification"),
        ):
            with (
                pytest.raises(sa.exc.DBAPIError, match="Journal en ajout seul"),
                conn.begin_nested(),
            ):
                conn.execute(statement.where(AuditLog.id == log_id))
        conn.rollback()
    engine.dispose()
