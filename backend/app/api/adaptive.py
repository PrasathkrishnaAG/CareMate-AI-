from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app.core.database import get_db
from backend.app.models.user import Patient
from backend.app.schemas.adaptive import DailyGuidanceResponse, AdaptiveReminderInsight
from backend.app.services.gemini_service import generate_daily_guidance_with_gemini
from backend.app.services.adaptive_engine import generate_adaptive_reminder_insights

router = APIRouter(prefix="/adaptive", tags=["Adaptive Health Pattern Intelligence"])

@router.get("/patient/{patient_id}/daily-guidance", response_model=DailyGuidanceResponse)
def get_daily_guidance(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    return generate_daily_guidance_with_gemini(patient_id, db)

@router.get("/patient/{patient_id}/reminder-insights", response_model=List[AdaptiveReminderInsight])
def get_reminder_insights(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    insights = generate_adaptive_reminder_insights(patient_id, db)
    return [AdaptiveReminderInsight(**i) for i in insights]
