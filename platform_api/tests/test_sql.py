"""Compilation SQL sans accès réseau, complément du test sur serveur."""

from importlib import import_module
from io import StringIO

from alembic.migration import MigrationContext
from alembic.operations import Operations

from platform_api.models import Base


def test_sql_postgresql():
    buffer = StringIO()
    ctx = MigrationContext.configure(
        dialect_name="postgresql", opts={"as_sql": True, "output_buffer": buffer}
    )
    revision = import_module("platform_api.migrations.versions.0001_platform")
    with Operations.context(ctx):
        revision.upgrade()
    sql = buffer.getvalue()
    assert sql.count("CREATE TABLE ") == 6
    for table in Base.metadata.sorted_tables:
        assert f"CREATE TABLE platform.{table.name} (" in sql
    assert "BEFORE UPDATE OR DELETE OR TRUNCATE" in sql
    assert "public." not in sql
