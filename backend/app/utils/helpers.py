
from datetime import datetime, timezone

from fastapi import HTTPException, status


def validate_attendance_status(status_value: str):
    allowed = [
        "present",
        "absent",
        "late",
        "excused",
    ]

    if status_value not in allowed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid attendance status",
        )

    return status_value


def calculate_attendance_percentage(
    present: int,
    total: int,
) -> float:

    if total <= 0:
        return 0.0

    return round((present / total) * 100, 2)


def get_current_datetime():
    return datetime.now(timezone.utc)


def normalize_email(email: str) -> str:
    return email.strip().lower()


def validate_enrollment_number(enrollment_number: str):
    enrollment_number = enrollment_number.strip()

    if not enrollment_number:
        raise HTTPException(
            status_code=400,
            detail="Enrollment number cannot be empty",
        )

    return enrollment_number


def create_success_response(
    message: str,
    data=None,
):
    return {
        "success": True,
        "message": message,
        "data": data,
    }
