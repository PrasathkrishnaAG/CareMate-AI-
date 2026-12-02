from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class AdherenceLogRequest(BaseModel):
    patientId: int
    medicationId: int
    scheduledTime: Optional[datetime] = None
    response: str                     # "Taken", "Delayed", "Missed"
    notes: Optional[str] = None
    latencyMinutes: Optional[int] = 0

class AdherenceRecordResponse(BaseModel):
    recordId: int
    patientId: int
    medicationId: int
    medicationName: Optional[str] = None
    dateTime: datetime
    actualTakenTime: Optional[datetime] = None
    response: str
    status: str
    notes: Optional[str] = None
    responseLatencyMinutes: int

    class Config:
        from_attributes = True

class AdherenceAnalytics(BaseModel):
    patientId: int
    totalScheduled: int
    takenCount: int
    delayedCount: int
    missedCount: int
    adherenceRate: float               # Percentage 0-100%
    averageDelayMinutes: float
    consecutiveMisses: int
    escalationTriggered: bool
    statusLabel: str                   # "Excellent", "Moderate", "At Risk"
