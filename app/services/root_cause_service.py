import time

from fastapi import HTTPException

from app.models.root_cause_analysis import (
    RootCauseAnalysis
)

from app.repositories.root_cause_repository import (
    RootCauseRepository
)

from app.agents.root_cause.factory import (
    RootCauseAgentFactory
)

from app.services.audit_service import (
    AuditService
)


class RootCauseService:

    @staticmethod
    def generate(
        db,
        reconciliation_id,
        user_id
    ):

        existing = (
            RootCauseRepository
            .get_analysis(
                db,
                reconciliation_id
            )
        )

        if existing:

            return {
                "analysis_id":
                    existing.analysis_id,

                "reconciliation_id":
                    existing.reconciliation_id,

                "root_cause":
                    existing.root_cause,

                "explanation":
                    existing.explanation,

                "confidence_score":
                    existing.confidence_score,

                "created_at":
                    existing.created_at
            }

        reconciliation = (
            RootCauseRepository
            .get_reconciliation(
                db,
                reconciliation_id
            )
        )

        if not reconciliation:

            raise HTTPException(
                status_code=404,
                detail="Reconciliation not found"
            )

        left_txn = (
            RootCauseRepository
            .get_transaction(
                db,
                reconciliation.left_source_txn_id
            )
        )

        right_txn = (
            RootCauseRepository
            .get_transaction(
                db,
                reconciliation.right_source_txn_id
            )
        )

        if not left_txn and not right_txn:

            raise HTTPException(
                status_code=400,
                detail=(
                    "No source transactions found "
                    "for reconciliation."
                )
            )

        start = time.time()

        agent = (
            RootCauseAgentFactory
            .create()
        )

        result = agent.analyze(
            reconciliation,
            left_txn,
            right_txn
        )

        duration = round(
            time.time() - start,
            3
        )

        entity = RootCauseAnalysis(
            reconciliation_id=
                reconciliation_id,

            root_cause=
                result["root_cause"],

            explanation=
                result["explanation"],

            confidence_score=
                result["confidence_score"]
        )

        saved = (
            RootCauseRepository
            .save_analysis(
                db,
                entity
            )
        )

        AuditService.record_agent_execution(
            db=db,
            reconciliation_id=
                reconciliation_id,
            agent_name=
                "RootCauseAgent",
            status=
                "SUCCESS",
            duration_seconds=
                duration
        )

        AuditService.log(
            db=db,
            user_id=user_id,
            action=
                "Generated Root Cause",
            entity_type=
                "RECONCILIATION",
            entity_id=
                reconciliation_id,
            status=
                "SUCCESS"
        )

        return {
            "analysis_id":
                saved.analysis_id,

            "reconciliation_id":
                saved.reconciliation_id,

            "root_cause":
                saved.root_cause,

            "explanation":
                saved.explanation,

            "confidence_score":
                saved.confidence_score,

            "created_at":
                saved.created_at
        }