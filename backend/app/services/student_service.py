
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.database.db_operations import (
    create_student,
    get_student,
    get_student_by_enrollment,
    get_all_students,
    get_students_by_class,
    is_student_enrolled,
)

from app.database.models import ClassStudent

from app.utils.helpers import (
    normalize_email,
    validate_enrollment_number,
)


def register_student(db: Session, student_data: dict):

    enrollment_number = validate_enrollment_number(
        student_data["enrollment_number"]
    )

    student_data["enrollment_number"] = enrollment_number

    if student_data.get("email"):
        student_data["email"] = normalize_email(
            student_data["email"]
        )

    existing = get_student_by_enrollment(
        db,
        enrollment_number,
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Student enrollment number already exists",
        )

    class_id = student_data.pop("class_id")

    from app.database.db_operations import get_class

    if get_class(db, class_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Class not found",
        )

    try:
        student = create_student(db, student_data)

        enrollment = ClassStudent(
            class_id=class_id,
            student_id=student.student_id,
        )

        db.add(enrollment)
        db.commit()
        db.refresh(student)

        return student

    except Exception:
        db.rollback()
        raise


def fetch_student(db: Session, student_id: int):

    student = get_student(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    return student


def fetch_all_students(db: Session):
    return get_all_students(db)


def fetch_class_students(db: Session, class_id: int):
    from app.database.db_operations import get_class

    if get_class(db, class_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Class not found",
        )

    return get_students_by_class(db, class_id)


def enroll_existing_student(
    db: Session,
    student_id: int,
    class_id: int,
):

    student = get_student(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    if is_student_enrolled(db, class_id, student_id):
        raise HTTPException(
            status_code=409,
            detail="Student already enrolled in this class",
        )

    enrollment = ClassStudent(
        class_id=class_id,
        student_id=student_id,
    )

    db.add(enrollment)
    db.commit()

    return enrollment
