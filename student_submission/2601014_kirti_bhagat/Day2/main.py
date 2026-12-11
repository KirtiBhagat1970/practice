from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

app = FastAPI()

@app.post("/student")
def student(data: StudentCreate):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="kirtiimcc2026@#",
        database="student"
    )
    cursor = connection.cursor()

    query = """
    INSERT INTO student (name, email, course)
    VALUES (%s, %s, %s)
    """
    values = (data.name, data.email, data.course)
    cursor.execute(query, values)

    connection.commit()
   

    return {
        "message": "Student inserted successfully",
        "fields":data.name+" "+data.email+" "+data.course
    }