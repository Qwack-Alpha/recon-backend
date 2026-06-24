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

from app.services.recommendation_service import (
    RecommendationService
)

router = APIRouter(
    prefix="/recommendation",
    tags=["Recommendation"]
)


@router.post(
    "/generate/{reconciliation_id}"
)
def generate_recommendation(

    reconciliation_id: int,

    user=Depends(
        require_role("ANALYST")
    ),

    db: Session = Depends(get_db)
):

    try:

        return (
            RecommendationService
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