from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from database import engine,sesssion_local,Base
import models,schemas,crud

app=FastAPI(title="student managemnet API",
            version="0.1.1")


Base.metadata.create_all(bind=engine)

def get_db():

    db=sesssion_local()
    try:
        yield db

    finally:
        db.close()

@app.post("/add_data/", response_model=schemas.StudentResponse)
def add_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)

@app.get("/get_data/", response_model=list[schemas.StudentResponse])
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)