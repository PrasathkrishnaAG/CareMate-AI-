import os
from pathlib import Path
from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    PROJECT_NAME: str = "CareMate AI"
    PROJECT_VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Database: Supports SQLite for immediate out-of-the-box demo/testing, 
    # or MySQL via DATABASE_URL="mysql+pymysql://user:password@localhost:3306/caremate_db"
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR}/caremate.db")
    
    # AI Engine (Google Gemini)
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    
    # Storage
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", str(BASE_DIR / "uploads"))
    DATASET_DIR: str = os.getenv("DATASET_DIR", str(BASE_DIR / "dataset"))
    
    # JWT Auth
    SECRET_KEY: str = os.getenv("SECRET_KEY", "caremate-ai-secret-key-2026-vit-capstone-swe3004")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))  # 24 hours

    # Caregiver Escalation Defaults
    ESCALATION_CONSECUTIVE_MISS_LIMIT: int = 2
    ADHERENCE_WARNING_THRESHOLD_PERCENT: float = 70.0
    
    class Config:
        env_file = f"{BASE_DIR}/.env"
        extra = "ignore"

settings = Settings()

# Ensure required directories exist
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.DATASET_DIR, exist_ok=True)
