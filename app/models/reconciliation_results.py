from sqlalchemy import (
    Column,
    Integer,
    Numeric,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func

from app.database.database import Base


class ReconciliationResult(Base):
    __tablename__ = "reconciliation_results"

    reconciliation_id = Column(
        Integer,
        primary_key=True
    )

    job_id = Column(
        Integer,
        ForeignKey("reconciliation_jobs.job_id")
    )

    left_source_txn_id = Column(
        Integer,
        ForeignKey(
            "source_transactions.source_txn_id"
        )
    )

    right_source_txn_id = Column(
        Integer,
        ForeignKey(
            "source_transactions.source_txn_id"
        ),
        nullable=True
    )

    match_status = Column(String(50))

    difference_amount = Column(
        Numeric(18, 2),
        default=0
    )

    confidence_score = Column(Integer)

    reconciliation_reason = Column(
        String(1000)
    )

    reconciled_at = Column(
        DateTime,
        server_default=func.now()
    )