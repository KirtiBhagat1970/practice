from fastapi import FastAPI,HTTPException
from pydantic import EmailStr,BaseModel
import mysql.connector

app=FastAPI()

class Login_data(BaseModel):
    name:str
    email:EmailStr
    password:str
    
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="kirtiimcc2026@#",
        database="login"
            )
    
@app.post("/register")
def register(data:Login_data):
    
    connection=get_connection()
    
    cursor=connection.cursor()
    
    cursor.execute(
    "SELECT id FROM student_login WHERE email = %s",(data.email,)
        )

    existing_user = cursor.fetchone()
    try:
        if existing_user:
            raise HTTPException(
            status_code=409,
            detail="Email already registered"
            )
            
        query="""
        insert into student_login(name,email,password) 
        values(%s,%s,%s)
        """
        values = (data.name, data.email, data.password)
        cursor.execute(query, values)
        
        connection.commit()
        
        
        return {
                "message": "Student inserted successfully",
                "fields":data.name+" "+data.email+" "+data.password
            }
    
    except HTTPException:
        raise
    
    finally:
        cursor.close()
        # connection.close()
        
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


@app.post("/login")
def login(data:LoginRequest):
    connection=get_connection()
        
    cursor=connection.cursor()
    
    try:
        # Check email in database
        query = """
                SELECT id, name, email, password
                FROM student_login
                WHERE email = %s
            """
    
        cursor.execute(query, (str(data.email),))
    
        user = cursor.fetchone()
    
        # Check whether user exists
        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
                )
    
        # Compare password
        if user[3] != data.password:
            raise HTTPException(
                    status_code=401,
                    detail="Invalid password"
                )
    
        return {
                "message": "Login successful",
                "id": user[0],
                "name": user[1],
                "email": user[2]
            }
    
    finally:
        cursor.close()
        connection.close()
        
    
    


