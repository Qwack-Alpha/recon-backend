from sqlalchemy.orm import Session

from app.core.security import (
    verify_password,
    create_access_token
)

from app.repositories.user_repository import (
    UserRepository
)


class AuthService:

    @staticmethod
    def login(
        db: Session,
        email: str,
        password: str
    ):
        user = UserRepository.get_by_email(
            db,
            email
        )

        if not user:
            return None

        if not verify_password(
            password,
            user.password_hash
        ):
            return None

        token = create_access_token(
            {
                "sub": str(user.user_id),
                "email": user.email,
                "role": user.role
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "user_id": user.user_id,
                "name": user.name,
                "email": user.email,
                "role": user.role
            }
        }