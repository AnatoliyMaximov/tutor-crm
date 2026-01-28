# seed_data.py
from database import SessionLocal
from models import City, Branch, User, Classroom, UserRole

db = SessionLocal()

# Город
taganrog = City(name="Таганрог")
db.add(taganrog)
db.commit()
db.refresh(taganrog)

# Филиалы
filial1 = Branch(name="Центр на Петровской", address="ул. Петровская, 45", city_id=taganrog.id)
filial2 = Branch(name="Филиал на Греческой", address="ул. Греческая, 12", city_id=taganrog.id)
db.add_all([filial1, filial2])
db.commit()
db.refresh(filial1)
db.refresh(filial2)

# Аудитории
classroom1 = Classroom(name="Аудитория 301", capacity=12, branch_id=filial1.id)
classroom2 = Classroom(name="Аудитория 302", capacity=8, branch_id=filial1.id)
classroom3 = Classroom(name="Компьютерный класс", capacity=10, branch_id=filial2.id)

db.add_all([classroom1, classroom2, classroom3])
db.commit()

# Пользователи
director = User(name="Анатолий Максимов", email="director@tutorcrm.ru", role=UserRole.DIRECTOR)
admin = User(name="Елена Петрова", email="admin@tutorcrm.ru", role=UserRole.ADMIN)
tutor = User(name="Иван Сидоров", email="tutor@tutorcrm.ru", role=UserRole.TUTOR)

# Привяжем пользователей к филиалам (через связь many-to-many)
director.branches = [filial1, filial2]
admin.branches = [filial1, filial2]
tutor.branches = [filial1, filial2]

db.add_all([director, admin, tutor])
db.commit()

print("✅ Данные заполнены: 2 филиала, 3 аудитории, 3 пользователя")
db.close()