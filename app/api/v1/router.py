from fastapi import APIRouter

from app.api.v1.endpoints.agents import (
    router as agents_router
)

from app.api.v1.endpoints.audit import (
    router as audit_router
)

from app.api.v1.endpoints.auth import (
    router as auth_router
)

from app.api.v1.endpoints.dashboard import (
    router as dashboard_router
)

from app.api.v1.endpoints.exceptions import (
    router as exceptions_router
)

from app.api.v1.endpoints.files import (
    router as files_router
)

from app.api.v1.endpoints.health import (
    router as health_router
)

from app.api.v1.endpoints.recommendation import (
    router as recommendation_router
)

from app.api.v1.endpoints.reconciliation import (
    router as reconciliation_router
)

from app.api.v1.endpoints.reports import (
    router as reports_router
)

from app.api.v1.endpoints.root_cause import (
    router as root_cause_router
)

from app.api.v1.endpoints.transactions import (
    router as transactions_router
)


api_router = APIRouter()


api_router.include_router(
    health_router
)

api_router.include_router(
    auth_router
)

api_router.include_router(
    dashboard_router
)

api_router.include_router(
    files_router
)

api_router.include_router(
    transactions_router
)

api_router.include_router(
    reconciliation_router
)

api_router.include_router(
    exceptions_router
)

api_router.include_router(
    root_cause_router
)

api_router.include_router(
    recommendation_router
)

api_router.include_router(
    audit_router
)

api_router.include_router(
    reports_router
)

api_router.include_router(
    agents_router
)