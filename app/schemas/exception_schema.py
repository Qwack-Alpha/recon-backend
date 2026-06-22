from pydantic import BaseModel


class ExceptionActionRequest(BaseModel):
    action: str
    comments: str | None = None