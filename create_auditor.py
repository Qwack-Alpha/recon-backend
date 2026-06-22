from app.database.database import SessionLocal

from app.models.users import User

from app.core.security import (
    hash_password
)

db = SessionLocal()

auditor = User(
    name="Auditor User",
    email="auditor@reconsphere.ai",
    password_hash=hash_password(
        "Auditor@123"
    ),
    role="AUDITOR"
)

db.add(auditor)
db.commit()

print("Auditor Created")