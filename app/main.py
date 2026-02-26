from fastapi import FastAPI
from app.api.routes import students, courses, auth
from app.core.config import settings

app = FastAPI (
    title= settings.PROJECT_NAME,
    version= settings.VERSION 
)

# Inclure les routes

app.include_router(
    auth.router,
    prefix="/api/auth",
    tags=["Authentication"]
)

app.include_router(
    students.router,
    prefix="api/studennts",
    tags=["students"]
)

app.include_router(
    courses.router,
    prefix= "/api/courses",
    tags=["courses"]
)

@app.get("/")
def root():
    return {"message" : "API de Gestion Universitaire"}