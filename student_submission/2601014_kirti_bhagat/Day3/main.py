from fastapi import FastAPI

app=FastAPI()

@app.get("/health")
def health():
    return{
        "meassge":"I am fine"
    }
    
@app.post("/record")
def record():
    return{
        "message":"record fetch successfully"
    }