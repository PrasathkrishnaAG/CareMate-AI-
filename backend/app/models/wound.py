from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.core.database import Base

class WoundScreening(Base):
    __tablename__ = "wound_screenings"

    screeningId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    imagePath = Column(String(255), nullable=False)
    screeningDate = Column(DateTime, default=datetime.utcnow, nullable=False)
    predictedClass = Column(String(100), nullable=False) # e.g., "Stage 1 Erythema / Pre-Ulcerative", "Intact Skin", "Superficial Ulcer"
    confidenceScore = Column(Float, nullable=False)      # e.g., 0.92
    screeningResult = Column(Text, nullable=False)       # Explainable assessment from Vision + Gemini
    referenceMatches = Column(Text, nullable=True)       # Matched reference dataset indices & metrics
    urgencyLevel = Column(String(50), default="Low")     # "Low", "Moderate", "High", "Critical"
    notes = Column(Text, nullable=True)

    patient = relationship("Patient", back_populates="wound_screenings")
