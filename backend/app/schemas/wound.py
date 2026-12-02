from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class ReferenceMatchItem(BaseModel):
    referenceId: str
    category: str
    similarityScore: float
    description: str
    clinicalNotes: str

class QualityCheckResult(BaseModel):
    isValid: bool
    message: str
    brightnessScore: float
    sharpnessScore: float

class WoundScreeningResponse(BaseModel):
    screeningId: int
    patientId: int
    imagePath: str
    screeningDate: datetime
    predictedClass: str
    confidenceScore: float
    urgencyLevel: str                   # "Low", "Moderate", "High", "Critical"
    screeningResult: str
    notes: Optional[str] = None
    qualityCheck: Optional[QualityCheckResult] = None
    referenceMatches: Optional[List[ReferenceMatchItem]] = []
    clinicalDisclaimer: str = "For preventive-care screening only. Does not replace professional medical diagnosis."

    class Config:
        from_attributes = True
