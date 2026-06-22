from fastapi import (
    Depends,
    HTTPException
)

from fastapi.security import (
    HTTPBearer
)

from app.core.security import (
    decode_token
)

security = HTTPBearer()


def get_current_user(
    credentials=Depends(security)
):

    payload = decode_token(
        credentials.credentials
    )

    if not payload:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    return payload


def require_role(*roles):

    def role_checker(

        user=Depends(
            get_current_user
        )

    ):

        if user["role"] not in roles:

            raise HTTPException(
                status_code=403,
                detail="Forbidden"
            )

        return user

    return role_checker