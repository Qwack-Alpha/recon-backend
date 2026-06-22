from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func

from app.database.database import Base


class Report(Base):
    __tablename__ = "reports"

    report_id = Column(
        Integer,
        primary_key=True
    )

    report_type = Column(
        String(100),
        nullable=False
    )

    file_name = Column(
        String(255)
    )

    generated_by = Column(
        Integer,
        ForeignKey("users.user_id")
    )

    storage_path = Column(
        String(1000)
    )

    generated_at = Column(
        DateTime,
        server_default=func.now()
    )