
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    LargeBinary,
    Float,
    UniqueConstraint,
    CheckConstraint,
    ForeignKeyConstraint,
)

from app.database.connection import Base


class Class(Base):
    __tablename__ = "classes"

    class_id = Column(Integer, primary_key=True, index=True)
    class_name = Column(String, nullable=False)
    section = Column(String, nullable=False)
    academic_year = Column(String, nullable=False)
    created_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )

    __table_args__ = (
        UniqueConstraint(
            "class_name",
            "section",
            "academic_year",
        ),
    )


class Teacher(Base):
    __tablename__ = "teachers"

    teacher_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    created_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )


class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    enrollment_number = Column(
        String,
        unique=True,
        nullable=False,
        index=True,
    )
    email = Column(String, nullable=True)
    created_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )
    updated_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )


class Subject(Base):
    __tablename__ = "subjects"

    subject_id = Column(Integer, primary_key=True, index=True)
    subject_name = Column(String, nullable=False)
    subject_code = Column(String, unique=True, nullable=True)
    created_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )


class ClassStudent(Base):
    __tablename__ = "class_students"

    id = Column(Integer, primary_key=True, index=True)
    class_id = Column(
        Integer,
        ForeignKey("classes.class_id"),
        nullable=False,
    )
    student_id = Column(
        Integer,
        ForeignKey("students.student_id"),
        nullable=False,
    )
    enrolled_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )

    __table_args__ = (
        UniqueConstraint("class_id", "student_id"),
    )


class ClassSubject(Base):
    __tablename__ = "class_subjects"

    id = Column(Integer, primary_key=True, index=True)
    class_id = Column(
        Integer,
        ForeignKey("classes.class_id"),
        nullable=False,
    )
    subject_id = Column(
        Integer,
        ForeignKey("subjects.subject_id"),
        nullable=False,
    )

    __table_args__ = (
        UniqueConstraint("class_id", "subject_id"),
    )


class FaceEmbedding(Base):
    __tablename__ = "face_embeddings"

    embedding_id = Column(Integer, primary_key=True, index=True)
    student_id = Column(
        Integer,
        ForeignKey("students.student_id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    embedding_data = Column(LargeBinary, nullable=False)
    model_name = Column(String, nullable=False)
    embedding_dimension = Column(Integer, nullable=False)
    created_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )


class AttendanceSession(Base):
    __tablename__ = "attendance_sessions"

    session_id = Column(Integer, primary_key=True, index=True)
    class_id = Column(Integer, nullable=False)
    subject_id = Column(Integer, nullable=False)
    teacher_id = Column(
        Integer,
        ForeignKey("teachers.teacher_id"),
        nullable=False,
    )
    session_date = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )
    status = Column(
        String,
        nullable=False,
        default="active",
    )
    created_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )
    confirmed_at = Column(Text, nullable=True)

    __table_args__ = (
        ForeignKeyConstraint(
            ["class_id", "subject_id"],
            ["class_subjects.class_id", "class_subjects.subject_id"],
        ),
        CheckConstraint(
            "status IN ('active', 'review', 'confirmed', 'cancelled')"
        ),
    )


class AttendanceRecord(Base):
    __tablename__ = "attendance_records"

    attendance_id = Column(Integer, primary_key=True, index=True)
    session_id = Column(
        Integer,
        ForeignKey(
            "attendance_sessions.session_id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )
    student_id = Column(
        Integer,
        ForeignKey("students.student_id"),
        nullable=False,
        index=True,
    )
    attendance_status = Column(String, nullable=False)
    marked_by = Column(String, nullable=False, default="manual")
    recognition_score = Column(Float, nullable=True)
    marked_at = Column(
        Text,
        nullable=False,
        server_default="CURRENT_TIMESTAMP",
    )

    __table_args__ = (
        UniqueConstraint("session_id", "student_id"),
        CheckConstraint(
            "attendance_status IN "
            "('present', 'absent', 'late', 'excused')"
        ),
        CheckConstraint(
            "marked_by IN ('automatic', 'manual')"
        ),
        CheckConstraint(
            "recognition_score IS NULL OR "
            "recognition_score BETWEEN -1 AND 1"
        ),
    )
