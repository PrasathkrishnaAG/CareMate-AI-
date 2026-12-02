import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.app.core.config import settings
from backend.app.core.database import engine, Base, SessionLocal
from backend.app.core.seed import seed_database

# Import routers
from backend.app.api.auth import router as auth_router
from backend.app.api.medications import router as medications_router
from backend.app.api.adherence import router as adherence_router
from backend.app.api.hydration import router as hydration_router
from backend.app.api.appointments import router as appointments_router
from backend.app.api.wound import router as wound_router
from backend.app.api.adaptive import router as adaptive_router
from backend.app.api.caregiver import router as caregiver_router
from backend.app.api.health_camps import router as health_camps_router
from backend.app.api.link import router as link_router

# Initialize all database tables
Base.metadata.create_all(bind=engine)

# Run seeder on startup
db = SessionLocal()
try:
    seed_database(db)
finally:
    db.close()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="Backend services for CareMate AI: Adaptive Medication Adherence & Preventive Care Assistant"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static uploads
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# Include Routers
app.include_router(auth_router, prefix=settings.API_V1_STR)
app.include_router(medications_router, prefix=settings.API_V1_STR)
app.include_router(adherence_router, prefix=settings.API_V1_STR)
app.include_router(hydration_router, prefix=settings.API_V1_STR)
app.include_router(appointments_router, prefix=settings.API_V1_STR)
app.include_router(wound_router, prefix=settings.API_V1_STR)
app.include_router(adaptive_router, prefix=settings.API_V1_STR)
app.include_router(caregiver_router, prefix=settings.API_V1_STR)
app.include_router(health_camps_router, prefix=settings.API_V1_STR)
app.include_router(link_router, prefix=settings.API_V1_STR)

@app.get("/")
def root():
    return {
        "status": "online",
        "system": "CareMate AI Platform",
        "version": settings.PROJECT_VERSION,
        "docs": "/docs"
    }

@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "system": "CareMate AI",
        "version": settings.PROJECT_VERSION
    }
