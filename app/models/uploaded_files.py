from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class UploadedFile(Base):
    __tablename__ = "uploaded_files"

    file_id = Column(Integer, primary_key=True)

    file_name = Column(String(255), nullable=False)

    source_type = Column(String(50), nullable=False)

    storage_path = Column(String(1000))

    status = Column(String(50))

    uploaded_by = Column(Integer, nullable=False)

    records_uploaded = Column(Integer, default=0)

    uploaded_at = Column(DateTime, server_default=func.now())