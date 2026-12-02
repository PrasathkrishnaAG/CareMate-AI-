from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class AppointmentBase(BaseModel):
    doctorName: str
    dateTime: datetime
    purpose: str
    status: Optional[str] = "Upcoming"
    notes: Optional[str] = None

class AppointmentCreate(AppointmentBase):
    patientId: int

class AppointmentResponse(AppointmentBase):
    appointmentId: int
    patientId: int

    class Config:
        from_attributes = True
