from datetime import datetime

from app.models.reconciliation_jobs import (
    ReconciliationJob
)

from app.models.reconciliation_results import (
    ReconciliationResult
)

from app.repositories.reconciliation_repository import (
    ReconciliationRepository
)


class ReconciliationService:

    @staticmethod
    def run_reconciliation(
        db,
        internal_file_id,
        bank_file_id
    ):

        job = ReconciliationJob(
            status="RUNNING",
            started_at=datetime.utcnow()
        )

        job = (
            ReconciliationRepository.create_job(
                db,
                job
            )
        )

        internal_txns = (
            ReconciliationRepository
            .get_transactions_by_file(
                db,
                internal_file_id
            )
        )

        bank_txns = (
            ReconciliationRepository
            .get_transactions_by_file(
                db,
                bank_file_id
            )
        )

        results = []

        matched_count = 0
        exception_count = 0

        bank_lookup = {
            (
                txn.source_reference,
                txn.currency,
                txn.transaction_date
            ): txn
            for txn in bank_txns
        }

        processed_bank_ids = set()

        for internal in internal_txns:

            key = (
                internal.source_reference,
                internal.currency,
                internal.transaction_date
            )

            bank = bank_lookup.get(key)

            if bank:

                processed_bank_ids.add(
                    bank.source_txn_id
                )

                if float(internal.amount) == float(bank.amount):

                    status = "MATCHED"
                    diff = 0
                    confidence = 100
                    reason = "Exact match"

                    matched_count += 1

                else:

                    status = "AMOUNT_MISMATCH"

                    diff = abs(
                        float(internal.amount)
                        - float(bank.amount)
                    )

                    confidence = 95

                    reason = (
                        "Amount mismatch"
                    )

                    exception_count += 1

                result = ReconciliationResult(
                    job_id=job.job_id,
                    left_source_txn_id=internal.source_txn_id,
                    right_source_txn_id=bank.source_txn_id,
                    match_status=status,
                    difference_amount=diff,
                    confidence_score=confidence,
                    reconciliation_reason=reason
                )

                results.append(result)

            else:

                exception_count += 1

                result = ReconciliationResult(
                    job_id=job.job_id,
                    left_source_txn_id=internal.source_txn_id,
                    right_source_txn_id=None,
                    match_status="MISSING_IN_BANK",
                    difference_amount=0,
                    confidence_score=100,
                    reconciliation_reason="No matching bank transaction"
                )

                results.append(result)

        for bank in bank_txns:

            if (
                bank.source_txn_id
                not in processed_bank_ids
            ):

                exception_count += 1

                result = ReconciliationResult(
                    job_id=job.job_id,
                    left_source_txn_id=None,
                    right_source_txn_id=bank.source_txn_id,
                    match_status="MISSING_IN_INTERNAL",
                    difference_amount=0,
                    confidence_score=100,
                    reconciliation_reason="No matching internal transaction"
                )

                results.append(result)

        ReconciliationRepository.save_results(
            db,
            results
        )

        job.records_processed = (
            len(internal_txns)
            + len(bank_txns)
        )

        job.matched_count = matched_count

        job.exception_count = (
            exception_count
        )

        job.completed_at = (
            datetime.utcnow()
        )

        job.status = "COMPLETED"

        ReconciliationRepository.update_job(
            db,
            job
        )

        return {
            "job_id": job.job_id,
            "status": job.status,
            "matched": matched_count,
            "exceptions": exception_count
        }