
from datetime import datetime

from sqlalchemy.orm import Session

from app.database.models import (
    Student,
    Teacher,
    Class,
    Subject,
    ClassStudent,
    ClassSubject,
    AttendanceSession,
    AttendanceRecord,
    FaceEmbedding,
)


# ==========================================
# STUDENT OPERATIONS
# ==========================================

def create_student(db: Session, student_data: dict):
    student = Student(**student_data)

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def get_student(db: Session, student_id: int):
    return db.query(Student).filter(
        Student.student_id == student_id
    ).first()


def get_student_by_enrollment(
    db: Session,
    enrollment_number: str,
):
    return db.query(Student).filter(
        Student.enrollment_number == enrollment_number
    ).first()


def get_all_students(db: Session):
    return db.query(Student).order_by(
        Student.name
    ).all()


def get_students_by_class(db: Session, class_id: int):
    return (
        db.query(Student)
        .join(ClassStudent)
        .filter(ClassStudent.class_id == class_id)
        .order_by(Student.name)
        .all()
    )


def delete_student(db: Session, student_id: int):
    student = get_student(db, student_id)

    if student is None:
        return False

    db.delete(student)
    db.commit()

    return True


# ==========================================
# TEACHER OPERATIONS
# ==========================================

def get_teacher_by_email(db: Session, email: str):
    return db.query(Teacher).filter(
        Teacher.email == email
    ).first()


def get_teacher(db: Session, teacher_id: int):
    return db.query(Teacher).filter(
        Teacher.teacher_id == teacher_id
    ).first()


# ==========================================
# CLASS AND SUBJECT OPERATIONS
# ==========================================

def get_class(db: Session, class_id: int):
    return db.query(Class).filter(
        Class.class_id == class_id
    ).first()


def get_subject(db: Session, subject_id: int):
    return db.query(Subject).filter(
        Subject.subject_id == subject_id
    ).first()


def is_student_enrolled(
    db: Session,
    class_id: int,
    student_id: int,
):
    return db.query(ClassStudent).filter(
        ClassStudent.class_id == class_id,
        ClassStudent.student_id == student_id,
    ).first() is not None


def is_subject_assigned(
    db: Session,
    class_id: int,
    subject_id: int,
):
    return db.query(ClassSubject).filter(
        ClassSubject.class_id == class_id,
        ClassSubject.subject_id == subject_id,
    ).first() is not None


# ==========================================
# FACE EMBEDDING OPERATIONS
# ==========================================

def save_face_embedding(
    db: Session,
    student_id: int,
    embedding_data: bytes,
    model_name: str,
    dimension: int,
):
    embedding = FaceEmbedding(
        student_id=student_id,
        embedding_data=embedding_data,
        model_name=model_name,
        embedding_dimension=dimension,
    )

    db.add(embedding)
    db.commit()
    db.refresh(embedding)

    return embedding


def get_face_embeddings(db: Session, student_id: int = None):
    query = db.query(FaceEmbedding)

    if student_id is not None:
        query = query.filter(
            FaceEmbedding.student_id == student_id
        )

    return query.all()


# ==========================================
# ATTENDANCE SESSION OPERATIONS
# ==========================================

def create_attendance_session(
    db: Session,
    class_id: int,
    subject_id: int,
    teacher_id: int,
):
    session = AttendanceSession(
        class_id=class_id,
        subject_id=subject_id,
        teacher_id=teacher_id,
        status="active",
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def get_attendance_session(db: Session, session_id: int):
    return db.query(AttendanceSession).filter(
        AttendanceSession.session_id == session_id
    ).first()


# ==========================================
# ATTENDANCE RECORD OPERATIONS
# ==========================================

def mark_attendance(
    db: Session,
    session_id: int,
    student_id: int,
    status: str,
    marked_by: str = "manual",
    recognition_score: float = None,
):
    record = db.query(AttendanceRecord).filter(
        AttendanceRecord.session_id == session_id,
        AttendanceRecord.student_id == student_id,
    ).first()

    if record:
        record.attendance_status = status
        record.marked_by = marked_by
        record.recognition_score = recognition_score
    else:
        record = AttendanceRecord(
            session_id=session_id,
            student_id=student_id,
            attendance_status=status,
            marked_by=marked_by,
            recognition_score=recognition_score,
        )

        db.add(record)

    db.commit()
    db.refresh(record)

    return record


def get_attendance_records(db: Session, session_id: int):
    return db.query(AttendanceRecord).filter(
        AttendanceRecord.session_id == session_id
    ).all()


def confirm_attendance_session(db: Session, session_id: int):
    session = get_attendance_session(db, session_id)

    if session is None:
        return None

    session.status = "confirmed"
    session.confirmed_at = datetime.utcnow().isoformat()

    db.commit()
    db.refresh(session)

    return session
