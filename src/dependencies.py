from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from src.auth import decode_token
from src.db import SessionLocal
from src.models import User

# Security scheme
security = HTTPBearer()


# DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Get current user from JWT
def get_current_user(credentials=Depends(security), db=Depends(get_db)):
    token = credentials.credentials

    if token.startswith("Bearer "):
        token = token.split(" ")[1]

    try:
        payload = decode_token(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).filter(User.id == payload["user_id"]).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


# Role-based access control
def require_role(roles):
    def checker(user=Depends(get_current_user)):
        if user.role not in roles:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user

    return checker
