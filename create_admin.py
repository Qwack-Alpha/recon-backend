from app.database.database import SessionLocal

from app.models.users import User

from app.core.security import (
    hash_password
)

db = SessionLocal()

admin = User(
    name="Admin User",
    email="admin@reconsphere.ai",
    password_hash=hash_password(
        "Admin@123"
    ),
    role="ADMIN"
)

db.add(admin)
db.commit()

print("Admin Created")