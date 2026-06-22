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

from app.repositories.audit_repository import (
    AuditRepository
)

router = APIRouter(
    prefix="/agents",
    tags=["Agents"]
)


@router.get("/executions")
def get_agent_executions(

    user=Depends(
        require_role("AUDITOR")
    ),

    db: Session = Depends(get_db)
):
    return (
        AuditRepository
        .get_executions(db)
    )