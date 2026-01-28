# schemas.py
from pydantic import BaseModel
from typing import Optional, List
from enum import Enum

class UserRoleEnum(str, Enum):
    DIRECTOR = "director"
    ADMIN = "admin"
    TUTOR = "tutor"

class CityRead(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class BranchRead(BaseModel):
    id: int
    name: str
    address: str
    city_id: int

    class Config:
        from_attributes = True

class UserRead(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    role: UserRoleEnum
    branch_ids: List[int] = []

    class Config:
        from_attributes = True

class ClassroomRead(BaseModel):
    id: int
    name: str
    capacity: int
    branch_id: int

    class Config:
        from_attributes = True

class StudentRead(BaseModel):
    id: int
    name: str
    grade: int
    phone: Optional[str] = None
    email: Optional[str] = None
    parent_name: Optional[str] = None
    parent_phone: Optional[str] = None
    subject: str
    tutor_id: Optional[int] = None
    branch_id: int

    class Config:
        from_attributes = True