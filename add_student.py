# add_student.py
from database import SessionLocal
from models import Student

db = SessionLocal()

# Найдём ID филиала и преподавателя вручную (из предыдущих данных)
# В реальном приложении мы бы делали запрос, но пока — жёстко укажем

student = Student(
    name="Артём Волков",
    grade=8,
    phone="+79001234567",
    email="artem.v@example.com",
    parent_name="Ольга Волкова",
    parent_phone="+79007654321",
    subject="Математика",
    tutor_id=3,      # ID Ивана Сидорова (из seed_data.py)
    branch_id=1      # ID "Центра на Петровской"
)

db.add(student)
db.commit()
db.refresh(student)

print(f"✅ Ученик добавлен: {student.name} (ID: {student.id})")
print(f"   Предмет: {student.subject}")
print(f"   Преподаватель ID: {student.tutor_id}")
print(f"   Филиал ID: {student.branch_id}")

db.close()