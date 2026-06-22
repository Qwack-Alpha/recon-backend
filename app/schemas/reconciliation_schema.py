from pydantic import BaseModel
from datetime import datetime


class ReconciliationRunRequest(BaseModel):
    internal_file_id: int
    bank_file_id: int


class ReconciliationRunResponse(BaseModel):
    job_id: int
    status: str
    matched: int
    exceptions: int


class ReconciliationJobResponse(BaseModel):
    job_id: int
    status: str
    records_processed: int
    matched_count: int
    exception_count: int
    started_at: datetime | None
    completed_at: datetime | None