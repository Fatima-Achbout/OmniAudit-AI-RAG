"""Service key: when ``Settings.api_key`` is set, every endpoint but ``/health`` asks for it.

The key is a shared secret between this service and the services that call it on the local
network (the audit service, rag_service). It is not a user login: users, roles and access to
audit files are the platform backend's (specification, section 6.2). See docs/api.md.
"""

import hmac
import logging
from typing import Annotated

from fastapi import Request, Security
from fastapi.security import APIKeyHeader

from doc_service.app.api.errors import ServiceError

logger = logging.getLogger("doc_service")

API_KEY_HEADER = "X-API-Key"
_header = APIKeyHeader(
    name=API_KEY_HEADER,
    auto_error=False,
    description="Service key, asked when DOC_SERVICE_API_KEY is set.",
)


def require_api_key(request: Request, key: Annotated[str | None, Security(_header)] = None) -> None:
    """Refuse the request (401 ``unauthorized``) when a key is configured and the request does
    not carry it. The comparison takes the same time whatever the key; neither key is logged."""
    expected: str = request.app.state.settings.api_key
    if not expected:
        return
    if key is None or not hmac.compare_digest(key.encode(), expected.encode()):
        logger.warning(
            "refused %s %s: %s",
            request.method,
            request.url.path,
            "no service key" if key is None else "wrong service key",
        )
        raise ServiceError(
            401,
            "unauthorized",
            f"A valid service key is required in the {API_KEY_HEADER} header.",
        )
