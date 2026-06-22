from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func

from app.database.database import Base


class ExceptionAction(Base):
    __tablename__ = "exception_actions"

    action_id = Column(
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

    action_type = Column(
        String(50),
        nullable=False
    )

    comments = Column(
        String(2000)
    )

    action_by = Column(
        Integer,
        ForeignKey("users.user_id")
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )