import time

from fastapi import HTTPException

from app.services.audit_service import (
    AuditService
)

from app.models.recommendations import (
    Recommendation
)

from app.repositories.recommendation_repository import (
    RecommendationRepository
)

from app.agents.recommendation.factory import (
    RecommendationAgentFactory
)


class RecommendationService:

    @staticmethod
    def generate(
        db,
        reconciliation_id,
        user_id
    ):

        existing = (
            RecommendationRepository
            .get_recommendation(
                db,
                reconciliation_id
            )
        )

        if existing:

            return {
                "recommendation_id":
                    existing.recommendation_id,

                "reconciliation_id":
                    existing.reconciliation_id,

                "recommended_action":
                    existing.recommended_action,

                "priority":
                    existing.priority,

                "confidence_score":
                    existing.confidence_score,

                "created_at":
                    existing.created_at
            }

        reconciliation = (
            RecommendationRepository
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

        root_cause = (
            RecommendationRepository
            .get_root_cause(
                db,
                reconciliation_id
            )
        )

        if not root_cause:

            raise HTTPException(
                status_code=400,
                detail=(
                    "Root Cause Analysis not found. "
                    "Generate Root Cause first."
                )
            )

        start = time.time()

        agent = (
            RecommendationAgentFactory
            .create()
        )

        result = agent.recommend(
            reconciliation,
            root_cause
        )

        duration = round(
            time.time() - start,
            3
        )

        entity = Recommendation(
            reconciliation_id=
                reconciliation_id,

            recommended_action=
                result[
                    "recommended_action"
                ],

            priority=
                result[
                    "priority"
                ],

            confidence_score=
                result[
                    "confidence_score"
                ]
        )

        saved = (
            RecommendationRepository
            .save(
                db,
                entity
            )
        )

        AuditService.record_agent_execution(
            db=db,
            reconciliation_id=
                reconciliation_id,
            agent_name=
                "RecommendationAgent",
            status=
                "SUCCESS",
            duration_seconds=
                duration
        )

        AuditService.log(
            db=db,
            user_id=user_id,
            action=
                "Generated Recommendation",
            entity_type=
                "RECONCILIATION",
            entity_id=
                reconciliation_id,
            status=
                "SUCCESS"
        )

        return {
            "recommendation_id":
                saved.recommendation_id,

            "reconciliation_id":
                saved.reconciliation_id,

            "recommended_action":
                saved.recommended_action,

            "priority":
                saved.priority,

            "confidence_score":
                saved.confidence_score,

            "created_at":
                saved.created_at
        }