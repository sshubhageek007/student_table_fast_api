from sqlalchemy import Column, Integer, String, Date
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    enrolled_date = Column(Date, nullable=False)
    age = Column(Integer, nullable=False)
    description = Column(String, nullable=True)
    credits = Column(Integer, default=0)
