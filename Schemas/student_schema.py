from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import Optional

class StudentBase(BaseModel):
    name: str = Field(..., example="John Doe")
    email: EmailStr
    enrolled_date: date
    age: int = Field(..., gt=0, example=20)
    description: Optional[str] = Field(None, example="A diligent student.")
    credits: int = Field(0, ge=0, le=10, example=5)

class StudentCreate(StudentBase):
    pass

class StudentUpdate(StudentBase):
    pass

class StudentOut(StudentBase):
    id: int

    class Config:
        orm_mode = True   # ✅ allows SQLAlchemy model → Pydantic conversion
