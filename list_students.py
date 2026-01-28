# list_students.py
from database import SessionLocal
from models import Student

db = SessionLocal()
students = db.query(Student).all()
for s in students:
    print(f"- {s.name}, {s.grade} кл., {s.subject}")
db.close()