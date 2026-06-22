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

from app.services.dashboard_service import (
    DashboardService
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/summary")
def dashboard_summary(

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
        DashboardService
        .get_summary(db)
    )


@router.get("/trends")
def dashboard_trends(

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
        DashboardService
        .get_trends(db)
    )


@router.get(
    "/exception-breakdown"
)
def exception_breakdown(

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
        DashboardService
        .get_exception_breakdown(db)
    )