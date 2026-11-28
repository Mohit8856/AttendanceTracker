
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.models import (
    AttendanceSession,
    AttendanceRecord,
    ClassStudent,
    Student,
)

from app.database.db_operations import (
    create_attendance_session,
    get_attendance_session,
    get_attendance_records,
    mark_attendance,
    is_subject_assigned,
    get_class,
)

from app.utils.helpers import calculate_attendance_percentage


def create_session(
    db: Session,
    class_id: int,
    subject_id: int,
    teacher_id: int,
):

    if get_class(db, class_id) is None:
        raise HTTPException(404, "Class not found")

    if not is_subject_assigned(db, class_id, subject_id):
        raise HTTPException(
            400,
            "Subject is not assigned to this class",
        )

    return create_attendance_session(
        db,
        class_id,
        subject_id,
        teacher_id,
    )


def validate_session(db: Session, session_id: int):

    session = get_attendance_session(db, session_id)

    if session is None:
        raise HTTPException(404, "Attendance session not found")

    if session.status not in ("active", "review"):
        raise HTTPException(
            400,
            "Attendance session is not open for changes",
        )

    return session


def mark_student(
    db: Session,
    session_id: int,
    student_id: int,
    attendance_status: str,
    marked_by: str = "manual",
    recognition_score: float = None,
):

    session = validate_session(db, session_id)

    enrollment = db.query(ClassStudent).filter(
        ClassStudent.class_id == session.class_id,
        ClassStudent.student_id == student_id,
    ).first()

    if enrollment is None:
        raise HTTPException(
            400,
            "Student is not enrolled in this class",
        )

    return mark_attendance(
        db,
        session_id,
        student_id,
        attendance_status,
        marked_by,
        recognition_score,
    )


def get_session_records(db: Session, session_id: int):

    session = get_attendance_session(db, session_id)

    if session is None:
        raise HTTPException(404, "Session not found")

    records = get_attendance_records(db, session_id)

    results = []

    for record in records:
        student = db.query(Student).filter(
            Student.student_id == record.student_id
        ).first()

        if student is None:
            continue

        results.append({
            "attendance_id": record.attendance_id,
            "session_id": record.session_id,
            "student_id": record.student_id,
            "student_name": student.name,
            "enrollment_number": student.enrollment_number,
            "attendance_status": record.attendance_status,
            "marked_by": record.marked_by,
            "recognition_score": record.recognition_score,
            "marked_at": record.marked_at,
        })

    return results


def get_session_summary(db: Session, session_id: int):

    session = get_attendance_session(db, session_id)

    if session is None:
        raise HTTPException(404, "Session not found")

    records = get_attendance_records(db, session_id)

    present = sum(
        r.attendance_status == "present" for r in records
    )

    absent = sum(
        r.attendance_status == "absent" for r in records
    )

    total = db.query(ClassStudent).filter(
        ClassStudent.class_id == session.class_id
    ).count()

    return {
        "total": total,
        "present": present,
        "absent": absent,
        "percentage": calculate_attendance_percentage(
            present,
            total,
        ),
    }


def generate_absent_students(db: Session, session_id: int):

    session = validate_session(db, session_id)

    enrolled_students = (
        db.query(Student)
        .join(ClassStudent)
        .filter(ClassStudent.class_id == session.class_id)
        .all()
    )

    existing_records = get_attendance_records(db, session_id)

    present_ids = {
        record.student_id
        for record in existing_records
        if record.attendance_status == "present"
    }

    absent_students = [
        student
        for student in enrolled_students
        if student.student_id not in present_ids
    ]

    # Set session to review, not confirmed.
    session.status = "review"

    db.commit()

    return absent_students


def confirm_session(db: Session, session_id: int):

    session = validate_session(db, session_id)

    if session.status != "review":
        raise HTTPException(
            400,
            "Generate and review attendance before confirmation",
        )

    enrolled_students = (
        db.query(Student)
        .join(ClassStudent)
        .filter(ClassStudent.class_id == session.class_id)
        .all()
    )

    records = get_attendance_records(db, session_id)

    present_ids = {
        record.student_id
        for record in records
        if record.attendance_status == "present"
    }

    try:
        for student in enrolled_students:
            existing = db.query(AttendanceRecord).filter(
                AttendanceRecord.session_id == session_id,
                AttendanceRecord.student_id == student.student_id,
            ).first()

            if existing is None:
                db.add(
                    AttendanceRecord(
                        session_id=session_id,
                        student_id=student.student_id,
                        attendance_status="absent",
                        marked_by="manual",
                    )
                )
            elif student.student_id not in present_ids:
                existing.attendance_status = "absent"

        session.status = "confirmed"

        from datetime import datetime, timezone

        session.confirmed_at = datetime.now(
            timezone.utc
        ).isoformat()

        db.commit()
        db.refresh(session)

        return session

    except Exception:
        db.rollback()
        raise
