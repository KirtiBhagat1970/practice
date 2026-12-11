from fastapi import FastAPI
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

