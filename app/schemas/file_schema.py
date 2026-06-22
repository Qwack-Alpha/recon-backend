from pydantic import BaseModel
from datetime import datetime


class FileUploadResponse(BaseModel):
    file_id: int
    file_name: str
    source_type: str
    records_uploaded: int
    status: str


class UploadedFileResponse(BaseModel):
    file_id: int
    file_name: str
    source_type: str
    uploaded_at: datetime
    records_uploaded: int