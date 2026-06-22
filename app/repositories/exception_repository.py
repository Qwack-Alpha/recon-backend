from sqlalchemy.orm import Session

from app.models.reconciliation_results import (
    ReconciliationResult
)

from app.models.source_transactions import (
    SourceTransaction
)

from app.models.root_cause_analysis import (
    RootCauseAnalysis
)

from app.models.recommendations import (
    Recommendation
)

from app.models.exception_actions import (
    ExceptionAction
)


class ExceptionRepository:

    @staticmethod
    def get_exceptions(
        db: Session
    ):
        return (
            db.query(
                ReconciliationResult
            )
            .filter(
                ReconciliationResult.match_status
                != "MATCHED"
            )
            .all()
        )

    @staticmethod
    def get_exception_detail(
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
    def get_root_cause(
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
    def get_recommendation(
        db: Session,
        reconciliation_id: int
    ):
        return (
            db.query(
                Recommendation
            )
            .filter(
                Recommendation.reconciliation_id
                == reconciliation_id
            )
            .first()
        )

    @staticmethod
    def save_action(
        db: Session,
        action: ExceptionAction
    ):
        db.add(action)
        db.commit()
        db.refresh(action)
        return action