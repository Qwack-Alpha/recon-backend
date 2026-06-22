from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func

from app.database.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    audit_id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=True
    )

    action = Column(
        String(500),
        nullable=False
    )

    entity_type = Column(
        String(100)
    )

    entity_id = Column(
        String(100)
    )

    status = Column(
        String(50)
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )