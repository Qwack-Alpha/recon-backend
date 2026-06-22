from app.database.database import SessionLocal

from app.models.users import User

from app.core.security import (
    hash_password
)

db = SessionLocal()

analyst = User(
    name="Analyst User",
    email="analyst@reconsphere.ai",
    password_hash=hash_password(
        "Analyst@123"
    ),
    role="ANALYST"
)

db.add(analyst)
db.commit()

print("Analyst Created")