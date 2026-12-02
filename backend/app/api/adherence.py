from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app.core.database import get_db
from backend.app.models.medication import Medication, AdherenceRecord
from backend.app.models.user import Patient
from backend.app.schemas.adherence import AdherenceLogRequest, AdherenceRecordResponse, AdherenceAnalytics
from backend.app.services.adaptive_engine import calculate_adherence_analytics
from backend.app.services.escalation_service import check_and_trigger_medication_escalation, trigger_immediate_missed_medication_alert

router = APIRouter(prefix="/adherence", tags=["Medication Adherence"])

@router.post("/log", response_model=AdherenceRecordResponse)
def log_adherence_response(payload: AdherenceLogRequest, db: Session = Depends(get_db)):
    """
    Logs an adherence event (Taken / Delayed / Missed) with latency,
    and checks if caregiver escalation needs to trigger.
    """
    patient = db.query(Patient).filter(Patient.patientId == payload.patientId).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    med = db.query(Medication).filter(Medication.medicationId == payload.medicationId).first()
    if not med:
        raise HTTPException(status_code=404, detail="Medication not found")

    from datetime import date
    today_start = datetime.combine(date.today(), datetime.min.time())
    today_end = datetime.combine(date.today(), datetime.max.time())

    # Check if a log already exists for this medication today
    record = (
        db.query(AdherenceRecord)
        .filter(
            AdherenceRecord.patientId == payload.patientId,
            AdherenceRecord.medicationId == payload.medicationId,
            AdherenceRecord.dateTime >= today_start,
            AdherenceRecord.dateTime <= today_end
        )
        .first()
    )

    sched_time = payload.scheduledTime or datetime.utcnow()
    latency = payload.latencyMinutes if payload.latencyMinutes is not None else 0
    if payload.response == "Delayed" and latency == 0:
        latency = 30 # Default assumed delay in minutes

    calc_status = "On-Time" if payload.response == "Taken" and latency <= 15 else ("Late" if payload.response == "Delayed" else "Missed")

    if record:
        record.response = payload.response
        record.status = calc_status
        record.actualTakenTime = datetime.utcnow() if payload.response in ["Taken", "Delayed"] else None
        record.notes = payload.notes
        record.responseLatencyMinutes = latency
    else:
        record = AdherenceRecord(
            patientId=payload.patientId,
            medicationId=payload.medicationId,
            dateTime=sched_time,
            actualTakenTime=datetime.utcnow() if payload.response in ["Taken", "Delayed"] else None,
            response=payload.response,
            status=calc_status,
            notes=payload.notes,
            responseLatencyMinutes=latency
        )
        db.add(record)

    db.commit()
    db.refresh(record)

    # Check for immediate caregiver alert and consecutive miss escalation
    if payload.response == "Missed":
        trigger_immediate_missed_medication_alert(payload.patientId, med.name, med.schedule, db)
        check_and_trigger_medication_escalation(payload.patientId, db)

    return AdherenceRecordResponse(
        recordId=record.recordId,
        patientId=record.patientId,
        medicationId=record.medicationId,
        medicationName=med.name,
        dateTime=record.dateTime,
        actualTakenTime=record.actualTakenTime,
        response=record.response,
        status=record.status,
        notes=record.notes,
        responseLatencyMinutes=record.responseLatencyMinutes
    )

@router.get("/patient/{patient_id}/history", response_model=List[AdherenceRecordResponse])
def get_adherence_history(patient_id: int, limit: int = 30, db: Session = Depends(get_db)):
    records = (
        db.query(AdherenceRecord)
        .filter(AdherenceRecord.patientId == patient_id)
        .order_by(AdherenceRecord.dateTime.desc())
        .limit(limit)
        .all()
    )

    results = []
    for r in records:
        med = db.query(Medication).filter(Medication.medicationId == r.medicationId).first()
        results.append(AdherenceRecordResponse(
            recordId=r.recordId,
            patientId=r.patientId,
            medicationId=r.medicationId,
            medicationName=med.name if med else "Unknown Medication",
            dateTime=r.dateTime,
            actualTakenTime=r.actualTakenTime,
            response=r.response,
            status=r.status,
            notes=r.notes,
            responseLatencyMinutes=r.responseLatencyMinutes
        ))
    return results

@router.get("/patient/{patient_id}/analytics", response_model=AdherenceAnalytics)
def get_patient_analytics(patient_id: int, db: Session = Depends(get_db)):
    return calculate_adherence_analytics(patient_id, db)
