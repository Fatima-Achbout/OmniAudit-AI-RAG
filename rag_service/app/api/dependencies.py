"""FastAPI dependencies of the contract RAG service."""

from rag_service.app import components as components_module
from rag_service.app.components import Components


def get_service_components() -> Components:
    """Return the process-wide components; override via ``app.dependency_overrides``."""
    return components_module.get_components()
