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

from app.schemas.exception_schema import (
    ExceptionActionRequest
)

from app.services.exception_service import (
    ExceptionService
)

router = APIRouter(
    prefix="/exceptions",
    tags=["Exceptions"]
)


@router.get("")
def get_exceptions(

    user=Depends(
        require_role(
            "ADMIN",
            "ANALYST",
            "AUDITOR"
        )
    ),

    db: Session = Depends(get_db)
):
    return (
        ExceptionService
        .get_exceptions(db)
    )


@router.get(
    "/{reconciliation_id}"
)
def get_exception_detail(

    reconciliation_id: int,

    user=Depends(
        require_role(
            "ADMIN",
            "ANALYST",
            "AUDITOR"
        )
    ),

    db: Session = Depends(get_db)
):
    return (
        ExceptionService
        .get_exception_detail(
            db,
            reconciliation_id
        )
    )


@router.post(
    "/{reconciliation_id}/action"
)
def take_action(

    reconciliation_id: int,

    request: ExceptionActionRequest,

    user=Depends(
        require_role("ANALYST")
    ),

    db: Session = Depends(get_db)
):
    return (
        ExceptionService
        .take_action(
            db,
            reconciliation_id,
            request.action,
            request.comments
        )
    )