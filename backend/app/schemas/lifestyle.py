from datetime import date
from typing import Optional
from pydantic import BaseModel

class HydrationLogRequest(BaseModel):
    patientId: int
    amountML: int = 250               # Quick log one standard glass (+250ml)

class HydrationResponse(BaseModel):
    hydrationId: int
    patientId: int
    date: date
    waterIntakeML: int
    targetML: int
    percentage: float
    glassesCount: int

    class Config:
        from_attributes = True

class LifestyleResponse(BaseModel):
    lifestyleId: int
    patientId: int
    dietPreference: Optional[str]
    waterIntakeML: int
    activityLevel: str
    notes: Optional[str]
    recordDate: date

    class Config:
        from_attributes = True
