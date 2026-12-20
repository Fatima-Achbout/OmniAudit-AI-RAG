"""Données métier du schéma PostgreSQL platform."""

from datetime import UTC, datetime
from enum import StrEnum
from typing import ClassVar
from uuid import uuid4

import sqlalchemy as sa
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Role(StrEnum):
    ANALYSTE = "analyste"
    APPROBATEUR = "approbateur"
    ADMIN = "admin"


class Statut(StrEnum):
    TRAITER = "À traiter"
    VERIFIER = "À vérifier"
    CONFORME = "Conforme — à approuver"
    JUSTIFIE = "Écart contractuellement justifié"
    NON_JUSTIFIE = "Écart non justifié détecté"
    ERREUR = "Erreur de traitement"


def utcnow() -> datetime:
    return datetime.now(UTC)


class Base(DeclarativeBase):
    metadata = sa.MetaData(schema="platform")
    type_annotation_map: ClassVar[dict] = {
        datetime: sa.DateTime(timezone=True),
        dict: sa.JSON,
    }


class Identifiant:
    id: Mapped[str] = mapped_column(
        sa.String(36), primary_key=True, default=lambda: str(uuid4())
    )


class User(Identifiant, Base):
    __tablename__ = "users"
    email: Mapped[str] = mapped_column(sa.String(254), unique=True)
    password_hash: Mapped[str]
    role: Mapped[Role] = mapped_column(
        sa.Enum(
            Role,
            values_callable=lambda cls: [x.value for x in cls],
            native_enum=False,
            create_constraint=True,
        )
    )
    active: Mapped[bool] = mapped_column(default=True)


class Dossier(Identifiant, Base):
    __tablename__ = "dossiers"
    fournisseur: Mapped[str]
    contrat: Mapped[str | None]
    statut: Mapped[Statut] = mapped_column(
        sa.Enum(
            Statut,
            values_callable=lambda cls: [x.value for x in cls],
            native_enum=False,
            create_constraint=True,
        ),
        default=Statut.TRAITER,
    )
    auteur_id: Mapped[str] = mapped_column(
        sa.ForeignKey("platform.users.id"), index=True
    )
    affectation_id: Mapped[str | None] = mapped_column(
        sa.ForeignKey("platform.users.id"), index=True
    )
    created_at: Mapped[datetime] = mapped_column(default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(default=utcnow, onupdate=utcnow)


class PieceDossier(Identifiant):
    dossier_id: Mapped[str] = mapped_column(
        sa.ForeignKey("platform.dossiers.id"), index=True
    )
    created_at: Mapped[datetime] = mapped_column(default=utcnow)


class Document(PieceDossier, Base):
    __tablename__ = "documents"
    type_document: Mapped[str]
    nom: Mapped[str]
    sha256: Mapped[str] = mapped_column(sa.String(64))
    chemin: Mapped[str]
    document_id: Mapped[str | None]
    extraction: Mapped[dict | None]


class Report(PieceDossier, Base):
    __tablename__ = "reports"
    __table_args__ = (
        sa.UniqueConstraint("dossier_id", "version"),
        sa.CheckConstraint("version > 0"),
    )
    version: Mapped[int]
    rapport: Mapped[dict]
    rules_version: Mapped[str]
    model: Mapped[str]


class Decision(PieceDossier, Base):
    __tablename__ = "decisions"
    __table_args__ = (
        sa.ForeignKeyConstraint(
            ["dossier_id", "report_version"],
            ["platform.reports.dossier_id", "platform.reports.version"],
        ),
        sa.UniqueConstraint("dossier_id", "idempotency_key"),
        sa.CheckConstraint("length(trim(motif)) > 0"),
    )
    report_version: Mapped[int]
    user_id: Mapped[str] = mapped_column(sa.ForeignKey("platform.users.id"))
    decision: Mapped[str]
    motif: Mapped[str]
    corrections: Mapped[list[dict]] = mapped_column(sa.JSON, default=list)
    idempotency_key: Mapped[str]


class AuditLog(Identifiant, Base):
    __tablename__ = "audit_log"
    user_id: Mapped[str] = mapped_column(sa.ForeignKey("platform.users.id"))
    dossier_id: Mapped[str | None] = mapped_column(
        sa.ForeignKey("platform.dossiers.id"), index=True
    )
    action: Mapped[str]
    cible: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(default=utcnow, index=True)
    rules_version: Mapped[str | None]
    model: Mapped[str | None]
    details: Mapped[dict] = mapped_column(default=dict)
