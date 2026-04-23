from fastapi import APIRouter, Depends, HTTPException
from src.models import User
from src.auth import hash_password, verify_password, create_token
from src.dependencies import get_db, get_current_user
import os

router = APIRouter(prefix="/auth")


@router.post("/signup")
def signup(data: dict, db=Depends(get_db)):
    print("DEBUG INPUT:", data)

    existing = db.query(User).filter(User.email == data["email"]).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        name=data["name"],
        email=data["email"],
        hashed_password=hash_password(data["password"]),
        role=data["role"],
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    print("USER CREATED:", user.id)

    return {"token": create_token({"user_id": user.id, "role": user.role})}


@router.post("/login")
def login(data: dict, db=Depends(get_db)):
    user = db.query(User).filter(User.email == data["email"]).first()

    if not user or not verify_password(data["password"], user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"token": create_token({"user_id": user.id, "role": user.role})}


@router.post("/monitoring-token")
def monitoring_token(data: dict, user=Depends(get_current_user)):
    if data["key"] != os.getenv("MONITORING_API_KEY"):
        raise HTTPException(status_code=401, detail="Invalid API key")

    return {
        "token": create_token(
            {"user_id": user.id, "role": user.role, "scope": "monitoring"}, 1
        )
    }
