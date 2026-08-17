from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
import models

from auth import router as auth_router
from upload import router as upload_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Powered Document Automation for Students",
    version="1.0"
)

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(upload_router)

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("templates/index.html")


@app.get("/dashboard")
def dashboard():
    return FileResponse("templates/dashboard.html")


@app.get("/health")
def health_check():
    return {
        "status": "Running",
        "application": "AI-Powered Document Automation for Students"
    }


@app.get("/about")
def about():
    return {
        "project": "AI-Powered Document Automation for Students",
        "version": "1.0",
        "backend": "FastAPI",
        "database": "SQLite",
        "features": [
            "User Registration",
            "User Login",
            "PDF Upload",
            "AI Summary",
            "Keyword Extraction",
            "Quiz Generation"
        ]
    }