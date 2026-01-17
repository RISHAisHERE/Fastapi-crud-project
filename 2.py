from fastapi import FastAPI 
app = FastAPI()
@app.get("/get-message/")
def get_messages():
    return{"message":"Hello World"}