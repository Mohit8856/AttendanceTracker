
from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Optional


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    enrollment_number: str = Field(min_length=1, max_length=50)
    email: Optional[EmailStr] = None
    class_id: int = Field(gt=0)


class StudentUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2)
    email: Optional[EmailStr] = None


class StudentResponse(BaseModel):
    student_id: int
    name: str
    enrollment_number: str
    email: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class StudentWithClassResponse(StudentResponse):
    class_id: int
