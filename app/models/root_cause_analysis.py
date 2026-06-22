from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func

from app.database.database import Base


class RootCauseAnalysis(Base):
    __tablename__ = "root_cause_analysis"

    analysis_id = Column(
        Integer,
        primary_key=True
    )

    reconciliation_id = Column(
        Integer,
        ForeignKey(
            "reconciliation_results.reconciliation_id"
        ),
        nullable=False,
        index=True
    )

    root_cause = Column(
        String(500),
        nullable=False
    )

    explanation = Column(
        String(2000)
    )

    confidence_score = Column(
        Integer
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )