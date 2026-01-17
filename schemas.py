from pydantic import BaseModel

class StudentCreate(BaseModel):
    
    name:str
    email:str
    department:str

class StudentResponse(StudentCreate):
    id:int

    class config:
        orm_mode=True