
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.student_schema import (
    StudentCreate,
    StudentResponse,
)

from app.services.student_service import (
    register_student,
    fetch_student,
    fetch_all_students,
    fetch_class_students,
)

from app.utils.security import get_current_teacher

router = APIRouter(
    prefix="/students",
    tags=["Students"],
)


@router.post("/", response_model=StudentResponse)
def create_student(
    data: StudentCreate,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    return register_student(
        db,
        data.model_dump(),
    )


@router.get("/", response_model=list[StudentResponse])
def list_students(
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    return fetch_all_students(db)


@router.get("/class/{class_id}")
def list_class_students(
    class_id: int,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    return fetch_class_students(db, class_id)


@router.get("/{student_id}", response_model=StudentResponse)
def get_student_details(
    student_id: int,
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):
    return fetch_student(db, student_id)
