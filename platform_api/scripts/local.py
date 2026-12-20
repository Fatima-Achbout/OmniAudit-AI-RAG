"""Entrées Uvicorn de démonstration, sans modification des autres services."""


def reconciliation():
    from reconciliation_service.app.api.routes import ServiceState
    from reconciliation_service.app.clients.rag_client import HttpContractClient
    from reconciliation_service.app.main import create_app

    return create_app(ServiceState(contract_client=HttpContractClient()))


def ephemeral():
    from platform_api.db import database
    from platform_api.main import create_app
    from platform_api.seed import seed

    conn = database().connect()
    conn.begin()
    seed(conn)
    return create_app(conn)
