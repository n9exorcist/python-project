# (.venv) PS C:\Users\narayanan.selvaraj\python project\langchain project\python learnings\Day3> ..\..\..\.venv\Scripts\python.exe -m uvicorn fastApi:app --reload

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Student model
class Student(BaseModel):
    name: str
    age: int
    course: str


# Temporary database
students = {}


# 1. CREATE - Add student
@app.post("/students/{student_id}")
def create_student(student_id: int, student: Student):

    if student_id in students:
        raise HTTPException(status_code=400, detail="Student already exists")

    students[student_id] = student

    return {"message": "Student created successfully", "student": student}


# 2. READ - Get all students
@app.get("/students")
def get_students():
    return students


# 3. READ - Get student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    return students[student_id]


# 4. UPDATE - Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    students[student_id] = student

    return {"message": "Student updated successfully", "student": student}


# 5. DELETE - Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    del students[student_id]

    return {"message": "Student deleted successfully"}