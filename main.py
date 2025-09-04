from fastapi import FastAPI
from database import engine, Base
from Routers import student_routers

# Create tables (only for dev, migrations with Alembic in prod)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student API with FastAPI + SQLAlchemy + Alembic")

# Include router
app.include_router(student_routers.router)
