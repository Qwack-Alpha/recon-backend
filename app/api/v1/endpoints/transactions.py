from datetime import date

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

from app.services.transaction_service import (
    TransactionService
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.get("")
def get_transactions(

    user=Depends(
        require_role(
            "ADMIN",
            "ANALYST",
            "AUDITOR"
        )
    ),

    page: int = 1,
    size: int = 10,
    search: str = None,
    matchStatus: str = None,
    sourceSystem: str = None,
    currency: str = None,
    dateFrom: date = None,
    dateTo: date = None,
    db: Session = Depends(get_db)
):

    return (
        TransactionService
        .get_transactions(
            db,
            page,
            size,
            search,
            matchStatus,
            sourceSystem,
            currency,
            dateFrom,
            dateTo
        )
    )


@router.get("/{reconciliation_id}")
def get_transaction_detail(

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
        TransactionService
        .get_transaction_detail(
            db,
            reconciliation_id
        )
    )