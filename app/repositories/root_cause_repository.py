from sqlalchemy.orm import Session

from app.models.root_cause_analysis import (
    RootCauseAnalysis
)

from app.models.reconciliation_results import (
    ReconciliationResult
)

from app.models.source_transactions import (
    SourceTransaction
)


class RootCauseRepository:

    @staticmethod
    def get_reconciliation(
        db: Session,
        reconciliation_id: int
    ):

        return (
            db.query(
                ReconciliationResult
            )
            .filter(
                ReconciliationResult.reconciliation_id
                == reconciliation_id
            )
            .first()
        )

    @staticmethod
    def get_transaction(
        db: Session,
        txn_id: int
    ):

        if not txn_id:
            return None

        return (
            db.query(
                SourceTransaction
            )
            .filter(
                SourceTransaction.source_txn_id
                == txn_id
            )
            .first()
        )

    @staticmethod
    def get_analysis(
        db: Session,
        reconciliation_id: int
    ):

        return (
            db.query(
                RootCauseAnalysis
            )
            .filter(
                RootCauseAnalysis.reconciliation_id
                == reconciliation_id
            )
            .first()
        )

    @staticmethod
    def save_analysis(
        db: Session,
        analysis: RootCauseAnalysis
    ):

        db.add(analysis)
        db.commit()
        db.refresh(analysis)

        return analysis