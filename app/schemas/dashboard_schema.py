from pydantic import BaseModel


class DashboardSummaryResponse(BaseModel):
    total_records: int
    matched: int
    exceptions: int
    auto_resolved: int
    pending_review: int
    success_rate: float


class ExceptionBreakdownResponse(BaseModel):
    reason: str
    count: int