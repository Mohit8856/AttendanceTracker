
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.db_operations import get_teacher_by_email

from app.schemas.teacher_schema import (
    TeacherLogin,
    TokenResponse,
    TeacherResponse,
)

from app.utils.security import (
    verify_password,
    create_access_token,
    get_current_teacher,
)

from app.utils.helpers import normalize_email

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post("/login")
def login(
    data: TeacherLogin,
    db: Session = Depends(get_db),
):

    email = normalize_email(data.email)

    teacher = get_teacher_by_email(db, email)

    if teacher is None or not verify_password(
        data.password,
        teacher.password_hash,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    token = create_access_token({
        "sub": str(teacher.teacher_id),
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "teacher": TeacherResponse.model_validate(
            teacher
        ).model_dump(),
    }


@router.get("/me", response_model=TeacherResponse)
def get_profile(
    teacher=Depends(get_current_teacher),
):
    return teacher
