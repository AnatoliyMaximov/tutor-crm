# models.py
from sqlalchemy import Column, Integer, String, ForeignKey, Enum
from sqlalchemy.orm import relationship
from database import Base
import enum

class UserRole(str, enum.Enum):
    DIRECTOR = "director"
    ADMIN = "admin"
    TUTOR = "tutor"

class City(Base):
    __tablename__ = "cities"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    branches = relationship("Branch", back_populates="city")

class Branch(Base):
    __tablename__ = "branches"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    address = Column(String)
    city_id = Column(Integer, ForeignKey("cities.id"))
    city = relationship("City", back_populates="branches")
    
    # Связь многие-ко-многим через строковое имя
    users = relationship(
        "User",
        secondary="user_branches",
        back_populates="branches"
    )
    classrooms = relationship("Classroom", back_populates="branch")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String, nullable=True)
    role = Column(Enum(UserRole), default=UserRole.TUTOR)
    
    branches = relationship(
        "Branch",
        secondary="user_branches",
        back_populates="users"
    )
class Classroom(Base):
    __tablename__ = "classrooms"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)          # Например: "Аудитория 301"
    capacity = Column(Integer, default=10)     # Макс. число учеников
    branch_id = Column(Integer, ForeignKey("branches.id"))
    
    # Связь: аудитория → филиал
    branch = relationship("Branch", back_populates="classrooms")

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    grade = Column(Integer)  # 5–9 класс
    phone = Column(String, nullable=True)
    email = Column(String, nullable=True)
    parent_name = Column(String, nullable=True)
    parent_phone = Column(String, nullable=True)
    subject = Column(String, index=True)  # "Математика", "Информатика"
    
    # Связь с преподавателем
    tutor_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    tutor = relationship("User")
    
    # Связь с филиалом (где проходят занятия)
    branch_id = Column(Integer, ForeignKey("branches.id"))
    branch = relationship("Branch")
  


# Добавь ЭТО в КОНЕЦ файла models.py
from sqlalchemy import Table, MetaData

# Важно: используем тот же metadata, что и Base
user_branches = Table(
    "user_branches",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("branch_id", Integer, ForeignKey("branches.id"), primary_key=True),
)