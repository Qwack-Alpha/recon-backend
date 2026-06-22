from sqlalchemy.orm import Session

from app.models.reconciliation_jobs import (
    ReconciliationJob
)

from app.models.reconciliation_results import (
    ReconciliationResult
)

from app.models.source_transactions import (
    SourceTransaction
)


class ReconciliationRepository:

    @staticmethod
    def create_job(
        db: Session,
        job: ReconciliationJob
    ):
        db.add(job)
        db.commit()
        db.refresh(job)
        return job

    @staticmethod
    def update_job(
        db: Session,
        job: ReconciliationJob
    ):
        db.commit()
        db.refresh(job)
        return job

    @staticmethod
    def save_results(
        db: Session,
        results: list
    ):
        db.add_all(results)
        db.commit()

    @staticmethod
    def get_transactions_by_file(
        db: Session,
        file_id: int
    ):
        return (
            db.query(SourceTransaction)
            .filter(
                SourceTransaction.file_id == file_id
            )
            .all()
        )

    @staticmethod
    def get_jobs(
        db: Session
    ):
        return db.query(
            ReconciliationJob
        ).all()

    @staticmethod
    def get_job_by_id(
        db: Session,
        job_id: int
    ):
        return (
            db.query(ReconciliationJob)
            .filter(
                ReconciliationJob.job_id == job_id
            )
            .first()
        )