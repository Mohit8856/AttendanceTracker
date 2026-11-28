
from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException,
)

from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import AttendanceSession, ClassStudent

from app.services.recognition_service import recognition_service
from app.services.attendance_service import (
    validate_session,
    mark_student,
)

from app.utils.security import get_current_teacher

router = APIRouter(
    prefix="/recognition",
    tags=["Face Recognition"],
)


@router.post("/identify")
async def identify_faces(
    session_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    teacher=Depends(get_current_teacher),
):

    session = validate_session(db, session_id)

    if session.teacher_id != teacher.teacher_id:
        raise HTTPException(
            status_code=403,
            detail="You cannot access this attendance session",
        )

    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid image",
        )

    image_bytes = await file.read()

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty",
        )

    if len(image_bytes) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Image exceeds the 10 MB limit",
        )

    matches = recognition_service.identify_faces(
        db,
        image_bytes,
        session.class_id,
    )

    enrolled_ids = {
        row.student_id
        for row in db.query(ClassStudent).filter(
            ClassStudent.class_id == session.class_id
        ).all()
    }

    recognized = []

    for match in matches:

        student_id = match["student_id"]

        # Ignore students belonging to another class.
        if student_id not in enrolled_ids:
            continue

        mark_student(
            db,
            session_id,
            student_id,
            "present",
            "automatic",
            match["similarity"],
        )

        recognized.append(match)

    session.status = "active"
    db.commit()

    return {
        "message": "Face recognition completed",
        "recognized_count": len(recognized),
        "recognized_students": recognized,
    }
