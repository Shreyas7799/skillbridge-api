from jose import jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
import os

SECRET = os.getenv("SECRET_KEY", "secret")
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"])


def hash_password(password):
    return pwd_context.hash(password)


def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)


def create_token(data: dict, expires_hours=24):
    to_encode = data.copy()
    to_encode["exp"] = datetime.now(timezone.utc) + timedelta(hours=expires_hours)
    return jwt.encode(to_encode, SECRET, algorithm=ALGORITHM)


def decode_token(token):
    return jwt.decode(token, SECRET, algorithms=[ALGORITHM])
