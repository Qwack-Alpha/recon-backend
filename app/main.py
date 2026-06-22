from fastapi import FastAPI

from app.database.database import Base, engine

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

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ReconSphere AI",
    version="1.0.0",
    description="AI Powered Cross Border Payment Reconciliation Platform"
)

app.include_router(
    api_router,
    prefix="/api/v1"
)

@app.get("/", tags=["Health"])
def health():
    return {
        "application": "ReconSphere AI",
        "status": "running"
    }