import math

from app.repositories.transaction_query_repository import (
    TransactionQueryRepository
)


class TransactionService:

    @staticmethod
    def get_transactions(
        db,
        page,
        size,
        search,
        match_status,
        source_system,
        currency,
        date_from,
        date_to
    ):

        rows, total = (
            TransactionQueryRepository
            .search_transactions(
                db,
                page,
                size,
                search,
                match_status,
                source_system,
                currency,
                date_from,
                date_to
            )
        )

        content = []

        for result, txn in rows:

            content.append({
                "reconciliationId":
                    result.reconciliation_id,

                "referenceNumber":
                    txn.source_reference,

                "sourceSystem":
                    txn.source_system,

                "amount":
                    float(txn.amount),

                "currency":
                    txn.currency,

                "matchStatus":
                    result.match_status,

                "differenceAmount":
                    float(
                        result.difference_amount
                        or 0
                    ),

                "confidenceScore":
                    result.confidence_score
            })

        return {
            "content": content,
            "page": page,
            "size": size,
            "totalElements": total,
            "totalPages":
                math.ceil(total / size)
                if total > 0
                else 0
        }

    @staticmethod
    def get_transaction_detail(
        db,
        reconciliation_id
    ):

        row = (
            TransactionQueryRepository
            .get_transaction_detail(
                db,
                reconciliation_id
            )
        )

        if not row:
            return None

        result, txn = row

        return {
            "reconciliationId":
                result.reconciliation_id,

            "referenceNumber":
                txn.source_reference,

            "sourceSystem":
                txn.source_system,

            "amount":
                float(txn.amount),

            "currency":
                txn.currency,

            "matchStatus":
                result.match_status,

            "differenceAmount":
                float(
                    result.difference_amount
                    or 0
                ),

            "confidenceScore":
                result.confidence_score,

            "reconciliationReason":
                result.reconciliation_reason
        }