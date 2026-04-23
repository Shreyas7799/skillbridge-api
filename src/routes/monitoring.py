from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer
from src.auth import decode_token

router = APIRouter(prefix="/monitoring")
security = HTTPBearer()


@router.get("/attendance")
def get_attendance(credentials=Depends(security)):
    payload = decode_token(credentials.credentials)

    if payload.get("scope") != "monitoring":
        raise HTTPException(status_code=401)

    return {"data": "monitoring access granted"}


@router.post("/attendance")
def not_allowed():
    raise HTTPException(status_code=405)
