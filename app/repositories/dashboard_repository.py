from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.reconciliation_results import (
    ReconciliationResult
)


class DashboardRepository:

    @staticmethod
    def get_total_records(
        db: Session
    ):
        return (
            db.query(
                ReconciliationResult
            )
            .count()
        )

    @staticmethod
    def get_matched_count(
        db: Session
    ):
        return (
            db.query(
                ReconciliationResult
            )
            .filter(
                ReconciliationResult.match_status
                == "MATCHED"
            )
            .count()
        )

    @staticmethod
    def get_exception_count(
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
            .count()
        )

    @staticmethod
    def get_exception_breakdown(
        db: Session
    ):
        return (
            db.query(
                ReconciliationResult.match_status,
                func.count()
            )
            .group_by(
                ReconciliationResult.match_status
            )
            .all()
        )

    @staticmethod
    def get_daily_trends(
        db: Session
    ):
        return (
            db.query(
                func.date(
                    ReconciliationResult.reconciled_at
                ),
                func.count()
            )
            .group_by(
                func.date(
                    ReconciliationResult.reconciled_at
                )
            )
            .all()
        )