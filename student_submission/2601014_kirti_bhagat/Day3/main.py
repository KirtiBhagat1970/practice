from fastapi import FastAPI

app=FastAPI()

@app.get("/health")
def health():
    return {
        "meassage":"I am fine"
    }

@app.post("/record")
def insert():
    return {
        "message":"record added succesfully"
    }