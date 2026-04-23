from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.models import Batch, BatchInvite, BatchStudent
from src.dependencies import get_db, require_role
from src.schemas import BatchCreateSchema
import uuid
from datetime import datetime, timedelta

router = APIRouter(prefix="/batches", tags=["Batches"])

@router.post("/")
def create_batch(
    data: BatchCreateSchema,
    db: Session = Depends(get_db),
    user=Depends(require_role(["trainer", "institution"])),
):
    batch = Batch(name=data.name, institution_id=data.institution_id)

    db.add(batch)
    db.commit()
    db.refresh(batch)

    return {"id": batch.id, "name": batch.name, "institution_id": batch.institution_id}

@router.post("/{id}/invite")
def invite(
    id: int, db: Session = Depends(get_db), user=Depends(require_role(["trainer"]))
):
    token = str(uuid.uuid4())

    invite = BatchInvite(
        batch_id=id,
        token=token,
        created_by=user.id,
        expires_at=datetime.utcnow() + timedelta(days=1),
        used=False,
    )

    db.add(invite)
    db.commit()
    db.refresh(invite)

    return {"invite_token": token, "expires_at": invite.expires_at}

@router.post("/join")
def join(
    data: dict, db: Session = Depends(get_db), user=Depends(require_role(["student"]))
):
    invite = (
        db.query(BatchInvite)
        .filter(BatchInvite.token == data["token"], BatchInvite.used == False)
        .first()
    )

    if not invite:
        raise HTTPException(status_code=404, detail="Invalid token")

    if invite.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Token expired")

    db.add(BatchStudent(batch_id=invite.batch_id, student_id=user.id))

    invite.used = True
    db.commit()

    return {"message": "Joined batch successfully"}

@router.get("/{id}/summary")
def batch_summary(
    id: int,
    db=Depends(get_db),
    user=Depends(require_role(["institution", "trainer"]))
):
    from src.models import BatchStudent, Session, Attendance

    total_students = db.query(BatchStudent).filter(
        BatchStudent.batch_id == id
    ).count()

    sessions = db.query(Session).filter(
        Session.batch_id == id
    ).all()

    session_ids = [s.id for s in sessions]

    total_attendance = db.query(Attendance).filter(
        Attendance.session_id.in_(session_ids)
    ).count()

    return {
        "batch_id": id,
        "total_students": total_students,
        "total_sessions": len(sessions),
        "attendance_records": total_attendance
    }