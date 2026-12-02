"""
CareMate AI — Authentication API
Separate login/register for Patient and Caregiver roles.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from backend.app.core.database import get_db
from backend.app.core.auth_utils import hash_password, verify_password, create_access_token
from backend.app.models.user import Patient, Caregiver
from backend.app.schemas.user import (
    PatientCreate, PatientResponse,
    CaregiverCreate, CaregiverResponse,
    LoginRequest, TokenResponse
)

router = APIRouter(prefix="/auth", tags=["Authentication & Profiles"])


# ── PATIENT REGISTER ──────────────────────────────────────────────────────────

@router.post("/patients/register", response_model=PatientResponse, status_code=201)
def register_patient(payload: PatientCreate, db: Session = Depends(get_db)):
    """Create a new patient account."""
    if not payload.email:
        raise HTTPException(status_code=400, detail="Email is required for registration.")
    existing = db.query(Patient).filter(Patient.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered as a patient.")

    patient_data = payload.model_dump(exclude={"password"})
    patient = Patient(**patient_data, passwordHash=hash_password(payload.password))
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient


# ── CAREGIVER REGISTER ────────────────────────────────────────────────────────

@router.post("/caregivers/register", response_model=CaregiverResponse, status_code=201)
def register_caregiver(payload: CaregiverCreate, db: Session = Depends(get_db)):
    """Create a new caregiver account."""
    existing = db.query(Caregiver).filter(Caregiver.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered as a caregiver.")

    cg_data = payload.model_dump(exclude={"password"})
    caregiver = Caregiver(**cg_data, passwordHash=hash_password(payload.password))
    db.add(caregiver)
    db.commit()
    db.refresh(caregiver)
    return caregiver


# ── UNIFIED LOGIN ─────────────────────────────────────────────────────────────

@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate patient or caregiver by email + password.
    role must be "patient" or "caregiver".
    Returns a JWT access token and basic user info.
    """
    role = payload.role.lower()

    if role == "patient":
        user = db.query(Patient).filter(Patient.email == payload.email).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid email or password.")
        if not user.passwordHash or not verify_password(payload.password, user.passwordHash):
            raise HTTPException(status_code=401, detail="Invalid email or password.")
        token = create_access_token({"sub": str(user.patientId), "role": "patient"})
        return TokenResponse(
            access_token=token,
            role="patient",
            userId=user.patientId,
            name=user.name
        )

    elif role == "caregiver":
        user = db.query(Caregiver).filter(Caregiver.email == payload.email).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid email or password.")
        if not user.passwordHash or not verify_password(payload.password, user.passwordHash):
            raise HTTPException(status_code=401, detail="Invalid email or password.")
        token = create_access_token({"sub": str(user.caregiverId), "role": "caregiver"})
        return TokenResponse(
            access_token=token,
            role="caregiver",
            userId=user.caregiverId,
            name=user.name
        )

    else:
        raise HTTPException(status_code=400, detail="role must be 'patient' or 'caregiver'.")


# ── LEGACY / READ ENDPOINTS (no auth required for demo) ──────────────────────

@router.post("/patients", response_model=PatientResponse)
def create_patient_legacy(payload: PatientCreate, db: Session = Depends(get_db)):
    """Legacy endpoint kept for compatibility with seed data."""
    patient_data = payload.model_dump(exclude={"password"})
    patient = Patient(
        **patient_data,
        passwordHash=hash_password(payload.password) if payload.password else None
    )
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient


@router.get("/patients", response_model=List[PatientResponse])
def get_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()


@router.get("/patients/{patient_id}", response_model=PatientResponse)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.post("/caregivers", response_model=CaregiverResponse)
def create_caregiver_legacy(payload: CaregiverCreate, db: Session = Depends(get_db)):
    cg_data = payload.model_dump(exclude={"password"})
    caregiver = Caregiver(
        **cg_data,
        passwordHash=hash_password(payload.password) if payload.password else None
    )
    db.add(caregiver)
    db.commit()
    db.refresh(caregiver)
    return caregiver


@router.get("/caregivers/{caregiver_id}", response_model=CaregiverResponse)
def get_caregiver(caregiver_id: int, db: Session = Depends(get_db)):
    cg = db.query(Caregiver).filter(Caregiver.caregiverId == caregiver_id).first()
    if not cg:
        raise HTTPException(status_code=404, detail="Caregiver not found")
    return cg
