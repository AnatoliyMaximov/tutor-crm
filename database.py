# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Путь к файлу базы данных (SQLite)
SQLALCHEMY_DATABASE_URL = "sqlite:///./tutor_crm.db"

# Создаём "движок" — объект, который управляет подключением к БД
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # Только для SQLite!
)

# Фабрика сессий — будет создавать новые сессии для работы с БД
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс, от которого будут наследоваться все модели (таблицы)
Base = declarative_base()