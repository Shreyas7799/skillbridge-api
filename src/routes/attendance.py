from fastapi import APIRouter, Depends, HTTPException
from src.models import Attendance, BatchStudent, Session
from src.dependencies import get_db, require_role

router = APIRouter(prefix="/attendance")


@router.post("/mark")
def mark(data: dict, db=Depends(get_db), user=Depends(require_role(["student"]))):
    session = db.query(Session).filter(Session.id == data["session_id"]).first()

    if not session:
        raise HTTPException(status_code=404)

    enrolled = (
        db.query(BatchStudent)
        .filter(
            BatchStudent.batch_id == session.batch_id,
            BatchStudent.student_id == user.id,
        )
        .first()
    )

    if not enrolled:
        raise HTTPException(status_code=403)

    attendance = Attendance(
        session_id=session.id, student_id=user.id, status=data["status"]
    )
    db.add(attendance)
    db.commit()
    return attendance
