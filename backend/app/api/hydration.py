from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.core.database import get_db
from backend.app.models.lifestyle import HydrationRecord
from backend.app.models.user import Patient
from backend.app.schemas.lifestyle import HydrationLogRequest, HydrationResponse

router = APIRouter(prefix="/hydration", tags=["Hydration"])

@router.post("/log", response_model=HydrationResponse)
def log_water_intake(payload: HydrationLogRequest, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.patientId == payload.patientId).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    today = date.today()
    record = (
        db.query(HydrationRecord)
        .filter(HydrationRecord.patientId == payload.patientId, HydrationRecord.date == today)
        .first()
    )

    if not record:
        record = HydrationRecord(
            patientId=payload.patientId,
            date=today,
            waterIntakeML=payload.amountML,
            targetML=2000
        )
        db.add(record)
    else:
        record.waterIntakeML += payload.amountML

    db.commit()
    db.refresh(record)

    pct = round((record.waterIntakeML / record.targetML) * 100.0, 1)
    glasses = record.waterIntakeML // 250

    return HydrationResponse(
        hydrationId=record.hydrationId,
        patientId=record.patientId,
        date=record.date,
        waterIntakeML=record.waterIntakeML,
        targetML=record.targetML,
        percentage=pct,
        glassesCount=glasses
    )

@router.get("/patient/{patient_id}/today", response_model=HydrationResponse)
def get_today_hydration(patient_id: int, db: Session = Depends(get_db)):
    today = date.today()
    record = (
        db.query(HydrationRecord)
        .filter(HydrationRecord.patientId == patient_id, HydrationRecord.date == today)
        .first()
    )

    if not record:
        record = HydrationRecord(
            patientId=patient_id,
            date=today,
            waterIntakeML=0,
            targetML=2000
        )
        db.add(record)
        db.commit()
        db.refresh(record)

    pct = round((record.waterIntakeML / record.targetML) * 100.0, 1)
    glasses = record.waterIntakeML // 250

    return HydrationResponse(
        hydrationId=record.hydrationId,
        patientId=record.patientId,
        date=record.date,
        waterIntakeML=record.waterIntakeML,
        targetML=record.targetML,
        percentage=pct,
        glassesCount=glasses
    )
