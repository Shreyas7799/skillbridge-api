from fastapi import APIRouter, Depends
from src.dependencies import get_db, require_role
from src.models import Batch, Session, Attendance

router = APIRouter(prefix="/institutions", tags=["Institutions"])


@router.get("/{id}/summary")
def institution_summary(
    id: int,
    db=Depends(get_db),
    user=Depends(require_role(["programme_manager"]))
):
    batches = db.query(Batch).filter(Batch.institution_id == id).all()
    batch_ids = [b.id for b in batches]

    sessions = db.query(Session).filter(Session.batch_id.in_(batch_ids)).all()
    session_ids = [s.id for s in sessions]

    attendance_count = db.query(Attendance).filter(
        Attendance.session_id.in_(session_ids)
    ).count()

    return {
        "institution_id": id,
        "total_batches": len(batches),
        "total_sessions": len(sessions),
        "attendance_records": attendance_count
    }

@router.get("/programme/summary")
def programme_summary(
    db=Depends(get_db),
    user=Depends(require_role(["programme_manager"]))
):
    from src.models import Batch, Session, Attendance

    total_batches = db.query(Batch).count()
    total_sessions = db.query(Session).count()
    total_attendance = db.query(Attendance).count()

    return {
        "total_batches": total_batches,
        "total_sessions": total_sessions,
        "attendance_records": total_attendance
    }