from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class ReconciliationJob(Base):
    __tablename__ = "reconciliation_jobs"

    job_id = Column(Integer, primary_key=True)

    status = Column(String(50))

    records_processed = Column(Integer, default=0)

    matched_count = Column(Integer, default=0)

    exception_count = Column(Integer, default=0)

    started_at = Column(DateTime)

    completed_at = Column(DateTime)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )