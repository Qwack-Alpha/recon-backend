from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.database.database import (
    get_db
)

from app.core.authorization import (
    require_role
)

from app.schemas.reconciliation_schema import (
    ReconciliationRunRequest
)

from app.services.reconciliation_service import (
    ReconciliationService
)

from app.repositories.reconciliation_repository import (
    ReconciliationRepository
)

router = APIRouter(
    prefix="/reconciliation",
    tags=["Reconciliation"]
)


@router.post("/run")
def run_reconciliation(
    request: ReconciliationRunRequest,
    
    user=Depends(
        require_role("ADMIN")
    ),

    db: Session = Depends(get_db)
):
    return (
        ReconciliationService
        .run_reconciliation(
            db,
            request.internal_file_id,
            request.bank_file_id
        )
    )


@router.get("/jobs")
def get_jobs(
    db: Session = Depends(get_db)
):
    return (
        ReconciliationRepository
        .get_jobs(db)
    )


@router.get("/jobs/{job_id}")
def get_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    return (
        ReconciliationRepository
        .get_job_by_id(
            db,
            job_id
        )
    )