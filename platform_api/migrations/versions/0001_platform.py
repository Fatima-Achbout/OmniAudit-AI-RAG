import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("email", sa.String(length=254), nullable=False),
        sa.Column("password_hash", sa.String(), nullable=False),
        sa.Column(
            "role",
            sa.Enum(
                "analyste",
                "approbateur",
                "admin",
                name="role",
                native_enum=False,
                create_constraint=True,
                schema="platform",
            ),
            nullable=False,
        ),
        sa.Column("active", sa.Boolean(), nullable=False),
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
        schema="platform",
    )
    op.create_table(
        "dossiers",
        sa.Column("fournisseur", sa.String(), nullable=False),
        sa.Column("contrat", sa.String(), nullable=True),
        sa.Column(
            "statut",
            sa.Enum(
                "À traiter",
                "À vérifier",
                "Conforme — à approuver",
                "Écart contractuellement justifié",
                "Écart non justifié détecté",
                "Erreur de traitement",
                name="statut",
                native_enum=False,
                create_constraint=True,
                schema="platform",
            ),
            nullable=False,
        ),
        sa.Column("auteur_id", sa.String(length=36), nullable=False),
        sa.Column("affectation_id", sa.String(length=36), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.ForeignKeyConstraint(
            ["affectation_id"],
            ["platform.users.id"],
        ),
        sa.ForeignKeyConstraint(
            ["auteur_id"],
            ["platform.users.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
        schema="platform",
    )
    op.create_index(
        op.f("ix_platform_dossiers_affectation_id"),
        "dossiers",
        ["affectation_id"],
        unique=False,
        schema="platform",
    )
    op.create_index(
        op.f("ix_platform_dossiers_auteur_id"),
        "dossiers",
        ["auteur_id"],
        unique=False,
        schema="platform",
    )
    op.create_table(
        "audit_log",
        sa.Column("user_id", sa.String(length=36), nullable=False),
        sa.Column("dossier_id", sa.String(length=36), nullable=True),
        sa.Column("action", sa.String(), nullable=False),
        sa.Column("cible", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("rules_version", sa.String(), nullable=True),
        sa.Column("model", sa.String(), nullable=True),
        sa.Column("details", sa.JSON(), nullable=False),
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.ForeignKeyConstraint(
            ["dossier_id"],
            ["platform.dossiers.id"],
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["platform.users.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
        schema="platform",
    )
    op.create_index(
        op.f("ix_platform_audit_log_created_at"),
        "audit_log",
        ["created_at"],
        unique=False,
        schema="platform",
    )
    op.create_index(
        op.f("ix_platform_audit_log_dossier_id"),
        "audit_log",
        ["dossier_id"],
        unique=False,
        schema="platform",
    )
    op.create_table(
        "documents",
        sa.Column("type_document", sa.String(), nullable=False),
        sa.Column("nom", sa.String(), nullable=False),
        sa.Column("sha256", sa.String(length=64), nullable=False),
        sa.Column("chemin", sa.String(), nullable=False),
        sa.Column("document_id", sa.String(), nullable=True),
        sa.Column("extraction", sa.JSON(), nullable=True),
        sa.Column("dossier_id", sa.String(length=36), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.ForeignKeyConstraint(
            ["dossier_id"],
            ["platform.dossiers.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
        schema="platform",
    )
    op.create_index(
        op.f("ix_platform_documents_dossier_id"),
        "documents",
        ["dossier_id"],
        unique=False,
        schema="platform",
    )
    op.create_table(
        "reports",
        sa.Column("version", sa.Integer(), nullable=False),
        sa.Column("rapport", sa.JSON(), nullable=False),
        sa.Column("rules_version", sa.String(), nullable=False),
        sa.Column("model", sa.String(), nullable=False),
        sa.Column("dossier_id", sa.String(length=36), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.CheckConstraint("version > 0"),
        sa.ForeignKeyConstraint(
            ["dossier_id"],
            ["platform.dossiers.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("dossier_id", "version"),
        schema="platform",
    )
    op.create_index(
        op.f("ix_platform_reports_dossier_id"),
        "reports",
        ["dossier_id"],
        unique=False,
        schema="platform",
    )
    op.create_table(
        "decisions",
        sa.Column("report_version", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.String(length=36), nullable=False),
        sa.Column("decision", sa.String(), nullable=False),
        sa.Column("motif", sa.String(), nullable=False),
        sa.Column("corrections", sa.JSON(), nullable=False),
        sa.Column("idempotency_key", sa.String(), nullable=False),
        sa.Column("dossier_id", sa.String(length=36), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.CheckConstraint("length(trim(motif)) > 0"),
        sa.ForeignKeyConstraint(
            ["dossier_id", "report_version"],
            ["platform.reports.dossier_id", "platform.reports.version"],
        ),
        sa.ForeignKeyConstraint(
            ["dossier_id"],
            ["platform.dossiers.id"],
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["platform.users.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("dossier_id", "idempotency_key"),
        schema="platform",
    )
    op.create_index(
        op.f("ix_platform_decisions_dossier_id"),
        "decisions",
        ["dossier_id"],
        unique=False,
        schema="platform",
    )

    if op.get_bind().dialect.name == "postgresql":
        op.execute("""
            CREATE FUNCTION platform.refuser_modification_journal() RETURNS trigger
            LANGUAGE plpgsql AS $$
            BEGIN
                RAISE EXCEPTION 'Journal en ajout seul';
            END;
            $$
        """)
        op.execute("""
            CREATE TRIGGER journal_immuable BEFORE UPDATE OR DELETE OR TRUNCATE
            ON platform.audit_log FOR EACH STATEMENT
            EXECUTE FUNCTION platform.refuser_modification_journal()
        """)
    else:
        for action in ("UPDATE", "DELETE"):
            op.execute(f"""
                CREATE TRIGGER platform.journal_{action} BEFORE {action} ON audit_log
                BEGIN SELECT RAISE(ABORT, 'Journal en ajout seul'); END
            """)


def downgrade() -> None:
    op.drop_index(
        op.f("ix_platform_decisions_dossier_id"),
        table_name="decisions",
        schema="platform",
    )
    op.drop_table("decisions", schema="platform")
    op.drop_index(
        op.f("ix_platform_reports_dossier_id"), table_name="reports", schema="platform"
    )
    op.drop_table("reports", schema="platform")
    op.drop_index(
        op.f("ix_platform_documents_dossier_id"),
        table_name="documents",
        schema="platform",
    )
    op.drop_table("documents", schema="platform")
    op.drop_index(
        op.f("ix_platform_audit_log_dossier_id"),
        table_name="audit_log",
        schema="platform",
    )
    op.drop_index(
        op.f("ix_platform_audit_log_created_at"),
        table_name="audit_log",
        schema="platform",
    )
    op.drop_table("audit_log", schema="platform")
    if op.get_bind().dialect.name == "postgresql":
        op.execute("DROP FUNCTION platform.refuser_modification_journal()")
    op.drop_index(
        op.f("ix_platform_dossiers_auteur_id"), table_name="dossiers", schema="platform"
    )
    op.drop_index(
        op.f("ix_platform_dossiers_affectation_id"),
        table_name="dossiers",
        schema="platform",
    )
    op.drop_table("dossiers", schema="platform")
    op.drop_table("users", schema="platform")
