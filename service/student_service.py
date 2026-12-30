
from model.student_model import Student
from repository.student_repository import StudentRepository
from service.schema import StudentCreate, StudentResponse, StudentUpdate


class StudentService:
    def __init__(self):
        self.repository = StudentRepository()

    def save_student(self,student__payload:StudentCreate):
        model = Student(**student__payload.model_dump())
        db_response = self.repository.add_student(model)
        return StudentResponse.model_validate(db_response)


    def get_all_students(self):
        student_list = self.repository.get_all_student()
        response_list = []
        for student in student_list:
               response_list.append(StudentResponse.model_validate(student))
        return response_list


    def delete_student(self,student_id:int):
        return self.repository.delete_student(student_id)

    def update_student(self, roll: str, student_payload: StudentUpdate):
        payload = student_payload.model_dump(exclude_unset=True, exclude_none=True)
        db_object = self.repository.update_student(roll, payload)
        return StudentResponse.model_validate(db_object)


