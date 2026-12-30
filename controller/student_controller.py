from fastapi import APIRouter, status

from service.schema import StudentCreate, StudentResponse, StudentUpdate
from service.student_service import StudentService

router = APIRouter(prefix="/student", tags=["Student"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.save_student(student)

@router.get("/", status_code=status.HTTP_200_OK)
def get_all_student():
    service = StudentService()
    return service.get_all_students()

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    service = StudentService()
    return service.delete_student (student_id)

@router.patch("/{roll}", status_code=status.HTTP_200_OK)
def update_student(roll: str, student: StudentUpdate):
    service = StudentService()
    return service.update_student(roll,student)

