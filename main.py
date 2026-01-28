# main.py
from fastapi import FastAPI, Depends, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Student

# Создаём таблицы (если ещё не созданы)
Base.metadata.create_all(bind=engine)

# Инициализация приложения
app = FastAPI(title="Tutor CRM", version="0.1.0")

# Подключение шаблонов и статики
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Зависимость для подключения к БД
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Главная страница — перенаправление на список учеников
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return RedirectResponse(url="/students")

# Страница: список учеников
@app.get("/students", response_class=HTMLResponse)
def students_page(request: Request, db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return templates.TemplateResponse("students.html", {"request": request, "students": students})

# Страница: форма добавления ученика (GET)
@app.get("/students/add", response_class=HTMLResponse)
def add_student_form(request: Request):
    return templates.TemplateResponse("add_student.html", {"request": request})

# Обработка формы добавления ученика (POST)
@app.post("/students/add")
def add_student(
    request: Request,
    name: str = Form(...),
    grade: int = Form(...),
    subject: str = Form(...),
    phone: str = Form(None),
    email: str = Form(None),
    parent_name: str = Form(None),
    parent_phone: str = Form(None),
    tutor_id: int = Form(None),
    branch_id: int = Form(...),
    db: Session = Depends(get_db)
):
    student = Student(
        name=name,
        grade=grade,
        subject=subject,
        phone=phone,
        email=email,
        parent_name=parent_name,
        parent_phone=parent_phone,
        tutor_id=tutor_id,
        branch_id=branch_id
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return RedirectResponse(url="/students", status_code=303)