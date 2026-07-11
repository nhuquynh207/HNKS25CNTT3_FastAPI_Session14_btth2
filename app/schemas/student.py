from pydantic import BaseModel

class StudentSchema(BaseModel):
    full_name: str
    email: str
    major: str
    gpa: float