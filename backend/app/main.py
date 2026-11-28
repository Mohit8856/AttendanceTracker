
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.connection import Base, engine

# Import models before creating tables.
from app.database import models

from app.routes import (
    auth_routes,
    student_routes,
    attendance_routes,
    recognition_routes,
)

app = FastAPI(
    title="SmartAttend API",
    description=(
        "AI-Based Face Recognition Attendance "
        "Management System"
    ),
    version="1.0.0",
)

# CORS configuration.
# Restrict allowed origins before production deployment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes.
app.include_router(
    auth_routes.router,
    prefix="/api",
)

app.include_router(
    student_routes.router,
    prefix="/api",
)

app.include_router(
    attendance_routes.router,
    prefix="/api",
)

app.include_router(
    recognition_routes.router,
    prefix="/api",
)


@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {
        "message": "Welcome to SmartAttend API",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "SmartAttend",
    }
