"""Parcours persistant après initialisation des comptes, depuis la racine."""

import os
import secrets
import subprocess
from contextlib import ExitStack
from pathlib import Path

import httpx

from platform_api.scripts.smoke import start


def main():
    for name in ("PLATFORM_DATABASE_URL", "PLATFORM_SEED_PASSWORD"):
        if not os.environ.get(name):
            raise SystemExit(f"{name} absente")
    local = {k: v for k, v in os.environ.items() if not k.startswith("PLATFORM_")}
    services = dict(
        local,
        RAG_PROFILE="local",
        CELERY_TASK_ALWAYS_EAGER="true",
        CELERY_BROKER_URL="memory://",
        CELERY_RESULT_BACKEND="cache+memory://",
    )
    platform = os.environ.copy()
    password = platform.pop("PLATFORM_SEED_PASSWORD")
    platform.setdefault("PLATFORM_JWT_SECRET", secrets.token_urlsafe(48))
    with ExitStack() as stack:
        client = stack.enter_context(httpx.Client(timeout=180, trust_env=False))
        start(stack, client, 8000, "rag_service.app.main:app", services)
        start(stack, client, 8001, "doc_service.app.main:app", services)
        start(stack, client, 8002, "platform_api.scripts.local:reconciliation", services)
        start(stack, client, 8003, "platform_api.main:create_app", platform)
        subprocess.run(
            ["node", "scripts/check_http.mjs"],
            cwd=Path("frontend"),
            env=dict(local, PLATFORM_SEED_PASSWORD=password),
            check=True,
        )


if __name__ == "__main__":
    main()
