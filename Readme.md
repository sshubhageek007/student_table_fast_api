# 📘 FastAPI Student API

A simple **CRUD API** for managing students, built with **FastAPI**, **SQLAlchemy**, **Alembic**, and **SQLite**.

---

## 🚀 Features
- ✅ Create, Read, Update, Delete students
- ✅ Validation using **Pydantic Schemas**
- ✅ Database models using **SQLAlchemy**
- ✅ Automatic migrations using **Alembic**
- ✅ Organized project structure with Routers, Schemas, Services, and Models

---

## 📂 Project Structure

fastapi-student-api/
│── alembic/ # Alembic migration files
│ ├── versions/ # Auto-generated migration scripts
│ └── env.py # Alembic environment setup
│
│── model/ # SQLAlchemy models
│ └── student_model.py
│
│── Routers/ # FastAPI route handlers
│ └── student_routers.py
│
│── Schemas/ # Pydantic schemas for validation
│ └── student_schemas.py
│
│── Services/ # Business logic layer
│ └── student_service.py
│
│── database.py # Database engine and session setup
│── main.py # FastAPI entry point
│── requirements.txt # Dependencies
│── README.md # Project documentation
│── alembic.ini # Alembic configuration



---

## 🛠️ Tech Stack
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - ORM for database
- [Alembic](https://alembic.sqlalchemy.org/) - Database migrations
- [Pydantic](https://docs.pydantic.dev/) - Data validation
- [SQLite](https://www.sqlite.org/) - Lightweight database

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/sshubhageek007/fastapi-student-api.git
cd fastapi-student-api


2️⃣ Create a virtual environment
python -m venv .venv
source .venv/bin/activate   # On Linux/Mac
.venv\Scripts\activate      # On Windows


3️⃣ Install dependencies
pip install -r requirements.txt


4️⃣ Run Alembic migrations
alembic upgrade head



5️⃣ Start the FastAPI server
uvicorn main:app --reload


📡 API Endpoints
Base URL
http://127.0.0.1:8000



| Method | Endpoint         | Description          |
| ------ | ---------------- | -------------------- |
| POST   | `/students/`     | Create a new student |
| GET    | `/students/`     | Get all students     |
| GET    | `/students/{id}` | Get student by ID    |
| PUT    | `/students/{id}` | Update student by ID |
| DELETE | `/students/{id}` | Delete student by ID |



📖 Example Request (Create Student)
POST /students/
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "enrolled_date": "2025-09-04",
  "age": 20,
  "description": "A diligent student.",
  "credits": 5
}