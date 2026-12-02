from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class CaregiverAlertResponse(BaseModel):
    alertId: int
    caregiverId: int
    patientId: int
    alertType: str
    severity: str
    message: str
    status: str
    createdAt: datetime

    class Config:
        from_attributes = True

class AlertUpdateStatus(BaseModel):
    status: str  # "Read", "Acknowledged"
