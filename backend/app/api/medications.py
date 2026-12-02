from datetime import datetime, date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app.core.database import get_db
from backend.app.models.medication import Medication, AdherenceRecord
from backend.app.models.user import Patient
from backend.app.schemas.medication import MedicationCreate, MedicationResponse, DailyScheduleItem

router = APIRouter(prefix="/medications", tags=["Medications"])

@router.post("/", response_model=MedicationResponse)
def add_medication(payload: MedicationCreate, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.patientId == payload.patientId).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    med = Medication(**payload.model_dump())
    db.add(med)
    db.commit()
    db.refresh(med)
    return med

@router.get("/patient/{patient_id}", response_model=List[MedicationResponse])
def get_patient_medications(patient_id: int, db: Session = Depends(get_db)):
    return db.query(Medication).filter(
        Medication.patientId == patient_id,
        Medication.isActive == True
    ).all()

@router.get("/patient/{patient_id}/today-schedule", response_model=List[DailyScheduleItem])
def get_today_medication_schedule(patient_id: int, db: Session = Depends(get_db)):
    """
    Computes today's schedule items for the patient, merging with today's logged adherence status.
    """
    meds = db.query(Medication).filter(
        Medication.patientId == patient_id,
        Medication.isActive == True
    ).all()

    today_start = datetime.combine(date.today(), datetime.min.time())
    today_end = datetime.combine(date.today(), datetime.max.time())

    today_logs = db.query(AdherenceRecord).filter(
        AdherenceRecord.patientId == patient_id,
        AdherenceRecord.dateTime >= today_start,
        AdherenceRecord.dateTime <= today_end
    ).all()

    # Map medicationId to latest log
    logs_by_med = {l.medicationId: l for l in today_logs}

    schedule_items = []
    for med in meds:
        # Schedule can contain comma separated times, e.g., "08:00, 20:00"
        times = [t.strip() for t in med.schedule.split(",") if t.strip()]
        if not times:
            times = ["08:00"]

        for t in times:
            log = logs_by_med.get(med.medicationId)
            status = log.response if log else "Pending"
            record_id = log.recordId if log else None
            latency = log.responseLatencyMinutes if log else None

            schedule_items.append(DailyScheduleItem(
                medicationId=med.medicationId,
                name=med.name,
                dosage=med.dosage,
                scheduledTime=t,
                mealTiming=med.mealTiming or "After Meal",
                instructions=med.instructions or "Take with water",
                status=status,
                recordId=record_id,
                responseLatencyMinutes=latency
            ))

    # Sort items by scheduled time
    schedule_items.sort(key=lambda x: x.scheduledTime)
    return schedule_items
