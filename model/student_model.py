from datetime import datetime, timezone
from database import Base
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import sessionmaker

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    roll = Column(String(100), nullable=False, unique=True)
    email = Column(String(100), nullable=True)
    gender = Column(String(100), nullable=True)
    phone = Column(String(100), nullable=True)
    temis = Column(Integer, nullable=True, unique=True)

    created_at = Column(DateTime,
                        nullable=False,
                        default= lambda: datetime.now(timezone.utc))

    updated_at = Column(DateTime, nullable= False,
                        default=lambda: datetime.now(timezone.utc),
                        onupdate=lambda: datetime.now(timezone.utc),)

