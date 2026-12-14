from fastapi import FastAPI
<<<<<<< HEAD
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
=======
from pydantic import BaseModel,EmailStr
import mysql.connector
app=FastAPI()

@app.get("/health")
def health():
    return {
        "Message":"I am fine"
    }

@app.get("/")
def greet():
    return {
        "message":"hello"
    } 
       
class input(BaseModel):
    name:str
    email:EmailStr
    course:str
    


print("student record updated")
@app.post("/insert")
def insert(data:input):
    connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="kirtiimcc2026@#",
            database="student"
        ) 
>>>>>>> f1dc9746b19d079eecb725212cd848b510aed761
    cursor = connection.cursor()

    query = """
    INSERT INTO student (name, email, course)
    VALUES (%s, %s, %s)
    """
    values = (data.name, data.email, data.course)
    cursor.execute(query, values)
<<<<<<< HEAD

=======
        
>>>>>>> f1dc9746b19d079eecb725212cd848b510aed761
    connection.commit()
   

    return {
<<<<<<< HEAD
        "message": "Student inserted successfully",
        "fields":data.name+" "+data.email+" "+data.course
    }
=======
            "message": "Student inserted successfully",
            "fields":data.name+" "+data.email+" "+data.course
        }  

>>>>>>> f1dc9746b19d079eecb725212cd848b510aed761
