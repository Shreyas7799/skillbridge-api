from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session as DBSession
from src.models import Session
from src.dependencies import get_db, require_role
from src.schemas import SessionCreateSchema

router = APIRouter(prefix="/sessions", tags=["Sessions"])


@router.post("/")
def create_session(
    data: SessionCreateSchema,
    db: DBSession = Depends(get_db),
    user=Depends(require_role(["trainer"])),
):
    session = Session(
        batch_id=data.batch_id,
        trainer_id=user.id,
        title=data.title,
        date=data.date,
        start_time=data.start_time,
        end_time=data.end_time,
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session
