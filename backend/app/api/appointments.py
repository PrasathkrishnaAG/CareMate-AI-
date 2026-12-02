from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app.core.database import get_db
from backend.app.models.appointment import Appointment
from backend.app.models.user import Patient
from backend.app.schemas.appointment import AppointmentCreate, AppointmentResponse

router = APIRouter(prefix="/appointments", tags=["Doctor Appointments"])

@router.post("/", response_model=AppointmentResponse)
def create_appointment(payload: AppointmentCreate, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.patientId == payload.patientId).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    apt = Appointment(**payload.model_dump())
    db.add(apt)
    db.commit()
    db.refresh(apt)
    return apt

@router.get("/patient/{patient_id}", response_model=List[AppointmentResponse])
def get_patient_appointments(patient_id: int, db: Session = Depends(get_db)):
    return (
        db.query(Appointment)
        .filter(Appointment.patientId == patient_id)
        .order_by(Appointment.dateTime.asc())
        .all()
    )

@router.patch("/{appointment_id}/status", response_model=AppointmentResponse)
def update_appointment_status(appointment_id: int, status: str, db: Session = Depends(get_db)):
    apt = db.query(Appointment).filter(Appointment.appointmentId == appointment_id).first()
    if not apt:
        raise HTTPException(status_code=404, detail="Appointment not found")

    apt.status = status
    db.commit()
    db.refresh(apt)
    return apt
