from fastapi import (
    FastAPI,
    Request
)

from fastapi.responses import (
    JSONResponse
)

from fastapi.exceptions import (
    RequestValidationError
)

from starlette.exceptions import (
    HTTPException as StarletteHTTPException
)

from app.database.database import (
    Base,
    engine
)

from app.models.users import User
from app.models.uploaded_files import UploadedFile
from app.models.source_transactions import SourceTransaction
from app.models.reconciliation_jobs import ReconciliationJob
from app.models.reconciliation_results import ReconciliationResult
from app.models.root_cause_analysis import RootCauseAnalysis
from app.models.recommendations import Recommendation
from app.models.exception_actions import ExceptionAction
from app.models.agent_execution import AgentExecution
from app.models.audit_logs import AuditLog
from app.models.reports import Report

from app.api.v1.router import (
    api_router
)

Base.metadata.create_all(
    bind=engine
)

app = FastAPI(
    title="ReconSphere AI",
    version="1.0.0",
    description=
        "AI Powered Cross Border Payment Reconciliation Platform"
)


@app.exception_handler(
    StarletteHTTPException
)
async def http_exception_handler(
    request: Request,
    exc: StarletteHTTPException
):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail
        }
    )


@app.exception_handler(
    RequestValidationError
)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "details": exc.errors()
        }
    )


@app.exception_handler(
    Exception
)
async def global_exception_handler(
    request: Request,
    exc: Exception
):

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Unexpected error occurred",
            "details": str(exc)
        }
    )


app.include_router(
    api_router,
    prefix="/api/v1"
)


@app.get(
    "/",
    tags=["Health"]
)
def health():

    return {
        "application":
            "ReconSphere AI",

        "status":
            "running"
    }