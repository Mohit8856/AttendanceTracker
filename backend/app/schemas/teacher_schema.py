
from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Optional


class TeacherLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1)


class TeacherCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=8)


class TeacherResponse(BaseModel):
    teacher_id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    teacher: TeacherResponse
