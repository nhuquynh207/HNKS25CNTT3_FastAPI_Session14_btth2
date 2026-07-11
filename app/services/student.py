from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.student import Student

def get_students(db: Session):
    return db.query(Student).all()

def get_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

def create_student(db: Session, student):
    new_student = Student(**student.model_dump())

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student

def update_student(db: Session, student_id: int, student_update):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.full_name = student_update.full_name
    student.email = student_update.email
    student.major = student_update.major
    student.gpa = student_update.gpa

    db.commit()
    db.refresh(student)

    return student

def delete_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Delete successfully"}