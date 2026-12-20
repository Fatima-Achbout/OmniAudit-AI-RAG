"""Migrations limitées au schéma platform, table de version comprise."""

from alembic import context
from sqlalchemy import Connection

from platform_api.db import database
from platform_api.models import Base


def migrate(connection: Connection) -> None:
    schema = "platform" if connection.dialect.name == "postgresql" else None
    if schema:
        connection.exec_driver_sql("CREATE SCHEMA IF NOT EXISTS platform")
    context.configure(
        connection=connection,
        target_metadata=Base.metadata,
        include_schemas=True,
        include_name=lambda name, type_, parents: type_ != "schema" or name == schema,
        version_table_schema=schema,
    )
    with context.begin_transaction():
        context.run_migrations()


provided = context.config.attributes.get("connection")
if provided is not None:
    migrate(provided)
else:
    engine = database()
    with engine.begin() as conn:
        migrate(conn)
    engine.dispose()
