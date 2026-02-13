from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class Student(BaseModel):
    id: int
    name: str
    age: int

@router.get("/students/{student_id}")
def get_student(student_id: int) -> Student:
    student = {"id": 1, "name": "John Doe", "age": 20}
    if student_id != student["id"]:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.post("/students/")
def create_student(student: Student) -> dict:
    return {"message": "Student created successfully"}

@router.put("/students/{student_id}")
def update_student(student_id: int, updated_data: Student) -> dict:
    if student_id != 1:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student updated successfully", "data": updated_data}

@router.delete("/students/{student_id}")
def delete_student(student_id: int) -> dict:
    if student_id != 1:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}