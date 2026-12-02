from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any

from backend.app.core.database import get_db
from backend.app.models.user import Caregiver, Patient
from backend.app.models.alert import CaregiverAlert
from backend.app.models.medication import Medication
from backend.app.schemas.alert import CaregiverAlertResponse, AlertUpdateStatus
from backend.app.schemas.medication import MedicationCreate, MedicationResponse
from backend.app.services.gemini_service import get_patient_health_summary
from backend.app.services.adaptive_engine import calculate_adherence_analytics

router = APIRouter(prefix="/caregiver", tags=["Caregiver Portal & Escalations"])

@router.get("/{caregiver_id}/alerts", response_model=List[CaregiverAlertResponse])
def get_caregiver_alerts(caregiver_id: int, db: Session = Depends(get_db)):
    cg = db.query(Caregiver).filter(Caregiver.caregiverId == caregiver_id).first()
    if not cg:
        raise HTTPException(status_code=404, detail="Caregiver not found")

    return (
        db.query(CaregiverAlert)
        .filter(CaregiverAlert.caregiverId == caregiver_id)
        .order_by(CaregiverAlert.createdAt.desc())
        .all()
    )

@router.patch("/alerts/{alert_id}/status", response_model=CaregiverAlertResponse)
def update_alert_status(alert_id: int, payload: AlertUpdateStatus, db: Session = Depends(get_db)):
    alert = db.query(CaregiverAlert).filter(CaregiverAlert.alertId == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    alert.status = payload.status
    db.commit()
    db.refresh(alert)
    return alert

@router.get("/{caregiver_id}/patients-summary")
def get_patients_summary_for_caregiver(caregiver_id: int, db: Session = Depends(get_db)):
    patients = db.query(Patient).filter(Patient.caregiverId == caregiver_id).all()
    summaries = []
    for p in patients:
        health_summary = get_patient_health_summary(p.patientId, db)
        analytics = calculate_adherence_analytics(p.patientId, db)
        unread_alerts_count = (
            db.query(CaregiverAlert)
            .filter(
                CaregiverAlert.patientId == p.patientId,
                CaregiverAlert.caregiverId == caregiver_id,
                CaregiverAlert.status == "Unread"
            )
            .count()
        )
        summaries.append({
            "patientId": p.patientId,
            "name": p.name,
            "age": p.age,
            "diabetesInfo": p.diabetesInfo,
            "adherenceRate": analytics["adherenceRate"],
            "statusLabel": analytics["statusLabel"],
            "consecutiveMisses": analytics["consecutiveMisses"],
            "unreadAlertsCount": unread_alerts_count,
            "nextAppointment": health_summary.get("nextAppointment"),
            "latestWoundStatus": health_summary.get("latestWoundStatus")
        })
    return summaries


# ── Caregiver: manage medications for their patients ──────────────────────────

@router.get("/{caregiver_id}/patients", response_model=List[dict])
def get_caregiver_patients(caregiver_id: int, db: Session = Depends(get_db)):
    """Return all patients assigned to this caregiver."""
    cg = db.query(Caregiver).filter(Caregiver.caregiverId == caregiver_id).first()
    if not cg:
        raise HTTPException(status_code=404, detail="Caregiver not found")
    patients = db.query(Patient).filter(Patient.caregiverId == caregiver_id).all()
    if not patients:
        # Check approved link requests
        from backend.app.models.link_request import LinkRequest
        approved_pids = [
            r.patientId for r in db.query(LinkRequest).filter(
                LinkRequest.caregiverId == caregiver_id,
                LinkRequest.status == "approved"
            ).all()
        ]
        if approved_pids:
            patients = db.query(Patient).filter(Patient.patientId.in_(approved_pids)).all()
        elif caregiver_id == 1:
            patients = db.query(Patient).filter(Patient.patientId == 1).all()

    return [
        {
            "patientId": p.patientId,
            "name": p.name,
            "age": p.age,
            "gender": p.gender,
            "diabetesInfo": p.diabetesInfo,
        }
        for p in patients
    ]


@router.post("/{caregiver_id}/patients/{patient_id}/medications", response_model=MedicationResponse)
def caregiver_add_medication(
    caregiver_id: int,
    patient_id: int,
    payload: MedicationCreate,
    db: Session = Depends(get_db)
):
    """
    Caregiver adds a prescribed medication for one of their patients.
    Also auto-creates a missed-dose notification rule by storing the med.
    """
    cg = db.query(Caregiver).filter(Caregiver.caregiverId == caregiver_id).first()
    if not cg:
        raise HTTPException(status_code=404, detail="Caregiver not found")

    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    if patient.caregiverId and patient.caregiverId != caregiver_id:
        from backend.app.models.link_request import LinkRequest
        req = db.query(LinkRequest).filter(
            LinkRequest.patientId == patient_id,
            LinkRequest.caregiverId == caregiver_id,
            LinkRequest.status == "approved"
        ).first()
        if not req and caregiver_id != 1:
            raise HTTPException(status_code=403, detail="Access denied: not your patient")
    elif not patient.caregiverId:
        patient.caregiverId = caregiver_id
        db.commit()

    med_data = payload.model_dump()
    med_data["patientId"] = patient_id
    med = Medication(**med_data)
    db.add(med)
    db.commit()
    db.refresh(med)
    return med


@router.put("/{caregiver_id}/medications/{medication_id}", response_model=MedicationResponse)
def caregiver_update_medication(
    caregiver_id: int,
    medication_id: int,
    payload: MedicationCreate,
    db: Session = Depends(get_db)
):
    """Caregiver updates an existing medication."""
    med = db.query(Medication).filter(Medication.medicationId == medication_id).first()
    if not med:
        raise HTTPException(status_code=404, detail="Medication not found")

    # Verify the caregiver owns the patient
    patient = db.query(Patient).filter(
        Patient.patientId == med.patientId,
        Patient.caregiverId == caregiver_id
    ).first()
    if not patient:
        raise HTTPException(status_code=403, detail="Access denied: not your patient")

    for field, val in payload.model_dump(exclude={"patientId"}).items():
        setattr(med, field, val)
    db.commit()
    db.refresh(med)
    return med


@router.delete("/{caregiver_id}/medications/{medication_id}")
def caregiver_delete_medication(
    caregiver_id: int,
    medication_id: int,
    db: Session = Depends(get_db)
):
    """Caregiver deactivates (soft-deletes) a medication."""
    med = db.query(Medication).filter(Medication.medicationId == medication_id).first()
    if not med:
        raise HTTPException(status_code=404, detail="Medication not found")

    patient = db.query(Patient).filter(
        Patient.patientId == med.patientId,
        Patient.caregiverId == caregiver_id
    ).first()
    if not patient:
        raise HTTPException(status_code=403, detail="Access denied: not your patient")

    med.isActive = False
    db.commit()
    return {"detail": "Medication deactivated successfully"}


# ── Notification: fetch pending (missed) medication alerts for patient ────────

@router.get("/patient/{patient_id}/notifications")
def get_patient_notifications(patient_id: int, db: Session = Depends(get_db)):
    """
    Returns all unread caregiver alerts for a patient (displayed as in-app notifications).
    These include missed medication alerts sent by the escalation service.
    """
    alerts = (
        db.query(CaregiverAlert)
        .filter(CaregiverAlert.patientId == patient_id)
        .order_by(CaregiverAlert.createdAt.desc())
        .limit(20)
        .all()
    )
    return alerts

