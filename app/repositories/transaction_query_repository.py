from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.reconciliation_results import (
    ReconciliationResult
)

from app.models.source_transactions import (
    SourceTransaction
)


class TransactionQueryRepository:

    @staticmethod
    def search_transactions(
        db: Session,
        page: int,
        size: int,
        search: str = None,
        match_status: str = None,
        source_system: str = None,
        currency: str = None,
        date_from=None,
        date_to=None
    ):

        query = (
            db.query(
                ReconciliationResult,
                SourceTransaction
            )
            .join(
                SourceTransaction,
                ReconciliationResult.left_source_txn_id
                == SourceTransaction.source_txn_id
            )
        )

        if search:
            query = query.filter(
                SourceTransaction.source_reference
                .contains(search)
            )

        if match_status:
            query = query.filter(
                func.upper(
                    ReconciliationResult.match_status
                )
                ==
                match_status.upper()
            )

        if source_system:
            query = query.filter(
                func.upper(
                    SourceTransaction.source_system
                )
                ==
                source_system.upper()
            )

        if currency:
            query = query.filter(
                func.upper(
                    SourceTransaction.currency
                )
                ==
                currency.upper()
            )

        if date_from:
            query = query.filter(
                SourceTransaction.transaction_date
                >= date_from
            )

        if date_to:
            query = query.filter(
                SourceTransaction.transaction_date
                <= date_to
            )

        total = query.count()

        rows = (
            query
            .order_by(
                ReconciliationResult.reconciliation_id.desc()
            )
            .offset(
                (page - 1) * size
            )
            .limit(
                size
            )
            .all()
        )

        return rows, total

    @staticmethod
    def get_transaction_detail(
        db: Session,
        reconciliation_id: int
    ):

        return (
            db.query(
                ReconciliationResult,
                SourceTransaction
            )
            .join(
                SourceTransaction,
                ReconciliationResult.left_source_txn_id
                == SourceTransaction.source_txn_id
            )
            .filter(
                ReconciliationResult.reconciliation_id
                == reconciliation_id
            )
            .first()
        )