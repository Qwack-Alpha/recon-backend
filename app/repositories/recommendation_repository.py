from sqlalchemy.orm import Session

from app.models.recommendations import (
    Recommendation
)

from app.models.reconciliation_results import (
    ReconciliationResult
)

from app.models.root_cause_analysis import (
    RootCauseAnalysis
)


class RecommendationRepository:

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
    def save(
        db: Session,
        recommendation: Recommendation
    ):
        db.add(recommendation)
        db.commit()
        db.refresh(recommendation)

        return recommendation