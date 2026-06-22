from app.models.exception_actions import (
    ExceptionAction
)

from app.repositories.exception_repository import (
    ExceptionRepository
)


class ExceptionService:

    @staticmethod
    def get_exceptions(
        db
    ):
        rows = (
            ExceptionRepository
            .get_exceptions(db)
        )

        return [
            {
                "reconciliationId":
                    row.reconciliation_id,

                "matchStatus":
                    row.match_status,

                "differenceAmount":
                    float(
                        row.difference_amount
                        or 0
                    ),

                "confidenceScore":
                    row.confidence_score
            }
            for row in rows
        ]

    @staticmethod
    def get_exception_detail(
        db,
        reconciliation_id
    ):

        reconciliation = (
            ExceptionRepository
            .get_exception_detail(
                db,
                reconciliation_id
            )
        )

        if not reconciliation:
            return None

        left_txn = None
        right_txn = None

        if reconciliation.left_source_txn_id:
            left_txn = (
                ExceptionRepository
                .get_transaction(
                    db,
                    reconciliation.left_source_txn_id
                )
            )

        if reconciliation.right_source_txn_id:
            right_txn = (
                ExceptionRepository
                .get_transaction(
                    db,
                    reconciliation.right_source_txn_id
                )
            )

        root_cause = (
            ExceptionRepository
            .get_root_cause(
                db,
                reconciliation_id
            )
        )

        recommendation = (
            ExceptionRepository
            .get_recommendation(
                db,
                reconciliation_id
            )
        )

        return {
            "reconciliation": {
                "reconciliationId":
                    reconciliation.reconciliation_id,

                "matchStatus":
                    reconciliation.match_status,

                "differenceAmount":
                    float(
                        reconciliation.difference_amount
                        or 0
                    ),

                "confidenceScore":
                    reconciliation.confidence_score
            },

            "leftTransaction":
                left_txn,

            "rightTransaction":
                right_txn,

            "rootCause":
                root_cause,

            "recommendation":
                recommendation
        }

    @staticmethod
    def take_action(
        db,
        reconciliation_id,
        action,
        comments
    ):

        entity = ExceptionAction(
            reconciliation_id=
                reconciliation_id,

            action_type=action,

            comments=comments
        )

        ExceptionRepository.save_action(
            db,
            entity
        )

        return {
            "success": True,
            "status": "UPDATED"
        }