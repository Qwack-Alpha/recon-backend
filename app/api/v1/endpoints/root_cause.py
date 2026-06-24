from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database.database import (
    get_db
)

from app.core.authorization import (
    require_role
)

from app.services.root_cause_service import (
    RootCauseService
)

router = APIRouter(
    prefix="/root-cause",
    tags=["Root Cause"]
)


@router.post(
    "/generate/{reconciliation_id}"
)
def generate_root_cause(

    reconciliation_id: int,

    user=Depends(
        require_role("ANALYST")
    ),

    db: Session = Depends(get_db)
):

    try:

        return (
            RootCauseService
            .generate(
                db,
                reconciliation_id,
                int(user["sub"])
            )
        )

    except HTTPException:
        raise

    except Exception as ex:

        raise HTTPException(
            status_code=500,
            detail=str(ex)
        )