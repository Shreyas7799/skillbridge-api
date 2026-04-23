from db import SessionLocal
from models import User
from auth import hash_password

db = SessionLocal()

for i in range(5):
    db.add(
        User(
            name=f"student{i}",
            email=f"student{i}@test.com",
            hashed_password=hash_password("pass"),
            role="student",
        )
    )

db.commit()
