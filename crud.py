from sqlalchemy.orm import session
from models import Student
from schemas import StudentCreate

def create_student(db:session, student:StudentCreate):
    db_student = Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def get_students(db:session):
    return db.query(Student).all()