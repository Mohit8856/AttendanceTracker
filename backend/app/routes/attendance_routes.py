
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.attendance_schema import (
    AttendanceSessionCreate,
    AttendanceCreate,
)

from app.services.attendance_service import (
    create_session,
    mark_student,
    get_session_records,
    get_session_summary,
    generate_absent_students,
    confirm_session,
)

from app.utils.security import get_current_teacher

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"],
)


@router.post("/sessions")
def create_new_session(
    data: AttendanceSessionCreate,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    if data.teacher_id != teacher.teacher_id:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=403,
            detail="You cannot create a session for another teacher",
        )

    session = create_session(
        db,
        data.class_id,
        data.subject_id,
        teacher.teacher_id,
    )

    return {
        "session_id": session.session_id,
        "class_id": session.class_id,
        "subject_id": session.subject_id,
        "teacher_id": session.teacher_id,
        "session_date": session.session_date,
        "status": session.status,
    }


@router.post("/records")
def create_attendance_record(
    data: AttendanceCreate,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    record = mark_student(
        db,
        data.session_id,
        data.student_id,
        data.attendance_status,
        data.marked_by,
        data.recognition_score,
    )

    return {
        "message": "Attendance recorded successfully",
        "attendance_id": record.attendance_id,
    }


@router.get("/sessions/{session_id}/records")
def get_records(
    session_id: int,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    return get_session_records(db, session_id)


@router.get("/sessions/{session_id}/summary")
def get_summary(
    session_id: int,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    return get_session_summary(db, session_id)


@router.get("/sessions/{session_id}/absent")
def get_absent(
    session_id: int,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    students = generate_absent_students(db, session_id)

    return [
        {
            "student_id": student.student_id,
            "name": student.name,
            "enrollment_number": student.enrollment_number,
        }
        for student in students
    ]


@router.post("/sessions/{session_id}/confirm")
def confirm_attendance(
    session_id: int,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    session = confirm_session(db, session_id)

    return {
        "message": "Attendance confirmed successfully",
        "session_id": session.session_id,
        "status": session.status,
    }
