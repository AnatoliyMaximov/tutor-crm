from database import Base, engine
from models import City, Branch, User, Classroom, Student

Base.metadata.create_all(bind=engine)
print("✅ Таблицы созданы: cities, branches, users, classrooms")