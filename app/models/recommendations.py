from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func

from app.database.database import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

    recommendation_id = Column(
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

    recommended_action = Column(
        String(1000),
        nullable=False
    )

    priority = Column(
        String(50)
    )

    confidence_score = Column(
        Integer
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )