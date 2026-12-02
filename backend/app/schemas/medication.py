from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class MedicationBase(BaseModel):
    name: str
    dosage: str
    schedule: str              # e.g., "08:00, 20:00"
    frequency: str             # e.g., "Twice Daily"
    instructions: Optional[str] = "Take with water"
    mealTiming: Optional[str] = "After Meal"
    isActive: Optional[bool] = True

class MedicationCreate(MedicationBase):
    patientId: int

class MedicationResponse(MedicationBase):
    medicationId: int
    patientId: int
    createdAt: datetime

    class Config:
        from_attributes = True

class DailyScheduleItem(BaseModel):
    medicationId: int
    name: str
    dosage: str
    scheduledTime: str         # "08:00"
    mealTiming: str
    instructions: str
    status: str                # "Pending", "Taken", "Delayed", "Missed"
    recordId: Optional[int] = None
    responseLatencyMinutes: Optional[int] = None
