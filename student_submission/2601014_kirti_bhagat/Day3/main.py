from fastapi import FastAPI
<<<<<<< HEAD
from pydantic import BaseModel, EmailStr
import mysql.connector
=======
>>>>>>> f1dc9746b19d079eecb725212cd848b510aed761

app=FastAPI()

@app.get("/health")
def health():
<<<<<<< HEAD
    return {
        "meassage":"I am fine"
    }

@app.post("/record")
def insert():
    return {
        "message":"record added succesfully"
    }
    
class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

def get_connection():
    return mysql.connector.connect(
            host="localhost",
            user="root",
            password="kirtiimcc2026@#",
            database="student"
        )

@app.post("/student")
def student(data: StudentCreate):
    connection=get_connection()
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
    

       
@app.get("/result")
def get_student():
    
    connection=get_connection()
    cursor=connection.cursor(dictionary=True)
    
    cursor.execute("select * from student")
    result=cursor.fetchall()
    
    cursor.close()
    
    return result


    
@app.put("/students/{id}")
def update_student(id: int, student: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    # Step 1: Check student exists
    cursor.execute(
        "SELECT * FROM student WHERE id = %s",
        (id,)
    )

    result = cursor.fetchone()

    if result is None:
        cursor.close()
        connection.close()
        return {"error": "Student not found"}

    # Step 2: Update student
    query = """
    UPDATE student
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        id
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student updated successfully"}


@app.delete("/delete_student/{id}")
def delete_student(id: int):

    connection = get_connection()
    cursor = connection.cursor()

    # Step 1: Check whether student exists
    cursor.execute(
        "SELECT * FROM student WHERE id = %s",
        (id,)
    )

    result = cursor.fetchone()

    if result is None:
        cursor.close()
        connection.close()
        return {"error": "Student not found"}

    # Step 2: Delete student
    cursor.execute(
        "DELETE FROM student WHERE id = %s",
        (id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student deleted successfully",
        "student_id": id
    }
=======
    return{
        "meassge":"I am fine"
    }
    
@app.post("/record")
def record():
    return{
        "message":"record fetch successfully"
    }
>>>>>>> f1dc9746b19d079eecb725212cd848b510aed761
