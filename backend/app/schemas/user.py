from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


# ── Caregiver ─────────────────────────────────────────────────────────────────

class CaregiverBase(BaseModel):
    name: str
    relation: str
    phone: str
    email: str
    address: Optional[str] = None


class CaregiverCreate(CaregiverBase):
    """Used by the public registration endpoint."""
    password: str


class CaregiverResponse(CaregiverBase):
    caregiverId: int
    createdAt: datetime

    class Config:
        from_attributes = True


# ── Patient ───────────────────────────────────────────────────────────────────

class PatientBase(BaseModel):
    name: str
    age: int
    gender: str
    height: Optional[float] = None
    weight: Optional[float] = None
    diabetesInfo: Optional[str] = None
    email: Optional[str] = None
    caregiverId: Optional[int] = None


class PatientCreate(PatientBase):
    """Used by the public registration endpoint."""
    password: str


class PatientResponse(PatientBase):
    patientId: int
    createdAt: datetime
    caregiver: Optional[CaregiverResponse] = None

    class Config:
        from_attributes = True


# ── Auth login / token ────────────────────────────────────────────────────────

class LoginRequest(BaseModel):
    email: str
    password: str
    role: str   # "patient" | "caregiver"


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    userId: int
    name: str
