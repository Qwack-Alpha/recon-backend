from pydantic import BaseModel


class TransactionResponse(BaseModel):
    reconciliation_id: int
    reference_number: str
    source_system: str
    amount: float
    currency: str
    match_status: str
    difference_amount: float
    confidence_score: int


class TransactionPageResponse(BaseModel):
    content: list
    page: int
    size: int
    total_elements: int
    total_pages: int