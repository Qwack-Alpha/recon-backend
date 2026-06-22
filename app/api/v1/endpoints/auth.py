from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.auth_schema import (
    LoginRequest
)

from app.services.auth_service import (
    AuthService
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    response = AuthService.login(
        db,
        request.email,
        request.password
    )

    if not response:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    return response