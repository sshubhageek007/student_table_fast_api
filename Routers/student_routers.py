from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from Schemas.student_schema import StudentCreate, StudentUpdate, StudentOut
from Services.student_service import (
    create_student, get_student, get_students, update_student, delete_student
)
from typing import List

router = APIRouter(prefix="/students", tags=["students"])

@router.post("/", response_model=StudentOut)
def create(student: StudentCreate, db: Session = Depends(get_db)):
    return create_student(db, student)

@router.get("/{student_id}", response_model=StudentOut)
def read(student_id: int, db: Session = Depends(get_db)):
    student = get_student(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.get("/", response_model=List[StudentOut])
def read_all(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_students(db, skip, limit)

@router.put("/{student_id}", response_model=StudentOut)
def update(student_id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    updated = update_student(db, student_id, student)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated

@router.delete("/{student_id}")
def delete(student_id: int, db: Session = Depends(get_db)):
    deleted = delete_student(db, student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"detail": "Student deleted successfully"}
