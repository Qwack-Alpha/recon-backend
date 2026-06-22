from sqlalchemy import func

from app.models.reconciliation_results import (
    ReconciliationResult
)

from app.models.root_cause_analysis import (
    RootCauseAnalysis
)

from app.models.recommendations import (
    Recommendation
)

from app.models.audit_logs import (
    AuditLog
)

from app.models.agent_execution import (
    AgentExecution
)


class ReportDataRepository:

    @staticmethod
    def reconciliation_summary(db):

        total = (
            db.query(
                ReconciliationResult
            )
            .count()
        )

        matched = (
            db.query(
                ReconciliationResult
            )
            .filter(
                ReconciliationResult.match_status
                == "MATCHED"
            )
            .count()
        )

        exceptions = total - matched

        success_rate = (
            round(
                (matched / total) * 100,
                2
            )
            if total > 0
            else 0
        )

        return {
            "total": total,
            "matched": matched,
            "exceptions": exceptions,
            "success_rate": success_rate
        }

    @staticmethod
    def top_root_causes(db):

        return (
            db.query(
                RootCauseAnalysis.root_cause,
                func.count().label(
                    "count"
                )
            )
            .group_by(
                RootCauseAnalysis.root_cause
            )
            .all()
        )

    @staticmethod
    def top_recommendations(db):

        return (
            db.query(
                Recommendation.recommended_action,
                func.count().label(
                    "count"
                )
            )
            .group_by(
                Recommendation.recommended_action
            )
            .all()
        )

    @staticmethod
    def exception_report(db):

        return (
            db.query(
                ReconciliationResult,
                RootCauseAnalysis,
                Recommendation
            )
            .outerjoin(
                RootCauseAnalysis,
                ReconciliationResult.reconciliation_id
                ==
                RootCauseAnalysis.reconciliation_id
            )
            .outerjoin(
                Recommendation,
                ReconciliationResult.reconciliation_id
                ==
                Recommendation.reconciliation_id
            )
            .filter(
                ReconciliationResult.match_status
                != "MATCHED"
            )
            .all()
        )

    @staticmethod
    def audit_report(db):

        audits = (
            db.query(
                AuditLog
            )
            .all()
        )

        executions = (
            db.query(
                AgentExecution
            )
            .all()
        )

        return (
            audits,
            executions
        )

    @staticmethod
    def aging_report(db):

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