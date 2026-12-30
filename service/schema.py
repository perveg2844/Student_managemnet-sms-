from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name: str
    age: int
    email: str
    roll: str

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str
    roll: str
    created_at: datetime

    class Config:
        from_attributes = True


    class StudentUpdate(BaseModel):
        name: Optional[str] =None
        age: Optional[int] =None
        email:Optional[str] =None


