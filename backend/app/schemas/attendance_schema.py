
from datetime import datetime
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


AttendanceStatus = Literal[
    "present",
    "absent",
    "late",
    "excused",
]


class AttendanceSessionCreate(BaseModel):
    class_id: int = Field(gt=0)
    subject_id: int = Field(gt=0)
    teacher_id: int = Field(gt=0)


class AttendanceSessionResponse(BaseModel):
    session_id: int
    class_id: int
    subject_id: int
    teacher_id: int
    session_date: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)


class AttendanceCreate(BaseModel):
    session_id: int = Field(gt=0)
    student_id: int = Field(gt=0)
    attendance_status: AttendanceStatus
    marked_by: Literal["automatic", "manual"] = "manual"
    recognition_score: Optional[float] = Field(
        default=None,
        ge=-1,
        le=1,
    )


class AttendanceResponse(BaseModel):
    attendance_id: int
    session_id: int
    student_id: int
    attendance_status: str
    marked_by: str
    recognition_score: Optional[float] = None
    marked_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AttendanceSummary(BaseModel):
    total: int
    present: int
    absent: int
    percentage: float


class AttendanceReview(BaseModel):
    session_id: int
    present_student_ids: list[int]
    absent_student_ids: list[int]
