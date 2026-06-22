from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func

from app.database.database import Base


class AgentExecution(Base):
    __tablename__ = "agent_execution"

    execution_id = Column(
        Integer,
        primary_key=True
    )

    reconciliation_id = Column(
        Integer,
        ForeignKey(
            "reconciliation_results.reconciliation_id"
        ),
        nullable=True
    )

    agent_name = Column(
        String(100),
        nullable=False
    )

    status = Column(
        String(50)
    )

    duration_seconds = Column(
        Float
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )