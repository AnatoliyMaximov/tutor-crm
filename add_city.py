# add_city.py
from database import SessionLocal
from models import City

# Создаём сессию — "соединение" с базой
db = SessionLocal()

# Создаём объект города
taganrog = City(name="Таганрог")

# Добавляем его в сессию
db.add(taganrog)

# Сохраняем изменения в базе
db.commit()

# Обновляем объект, чтобы получить ID из базы
db.refresh(taganrog)

# Выводим результат
print(f"✅ Город добавлен: {taganrog.name} (ID: {taganrog.id})")

# Закрываем сессию
db.close()