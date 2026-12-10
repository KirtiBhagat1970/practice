# from fastapi import FastAPI

# app=FastAPI()

# @app.get("/")
# def greet():
#     return {
#         "message":"hello"
#     }
    

# # Addition
# @app.post("/add")
# def add(num1: int, num2: int):
#     return {"result": num1 + num2}


# # Subtraction
# @app.post("/sub")
# def sub(num1: int, num2: int):
#     return {"result": num1 - num2}


# # Multiplication
# @app.post("/mul")
# def mul(num1: float, num2: float):
#     return {"result": num1 * num2}


# # Division
# @app.post("/div")
# def div(num1: float, num2: float):
#     if num2 == 0:
#         return {"error": "Cannot divide by zero"}

#     return {"result": num1 / num2}


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_headers=["*"],allow_methods=["*"])

class CalculatorInput(BaseModel):
    num1:int
    num2:int

@app.post("/add")
def add(data:CalculatorInput):
    return{
        "result":data.num1+data.num2
    }

@app.post("/sub")
def sub(data:CalculatorInput):
    return{
        "result":data.num1-data.num2
    }

@app.post("/mul")
def mul(data:CalculatorInput):
    return{
        "result":data.num1*data.num2
    }

@app.post("/div")
def div(data:CalculatorInput):
    try: 
        return{
            "result":data.num1//data.num2
        }
    except ZeroDivisionError as e:
        print("Cannot Divide by zero",e)
        
