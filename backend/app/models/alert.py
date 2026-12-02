from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.core.database import Base

class CaregiverAlert(Base):
    __tablename__ = "caregiver_alerts"

    alertId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    caregiverId = Column(Integer, ForeignKey("caregivers.caregiverId"), nullable=False)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    alertType = Column(String(100), nullable=False) # "Repeated Missed Dose", "High Wound Urgency", "Low Adherence Alert"
    severity = Column(String(20), default="Warning") # "Info", "Warning", "Critical"
    message = Column(Text, nullable=False)
    status = Column(String(20), default="Unread")    # "Unread", "Read", "Acknowledged"
    createdAt = Column(DateTime, default=datetime.utcnow)

    caregiver = relationship("Caregiver", back_populates="alerts")
    patient = relationship("Patient", back_populates="alerts")


class AIRecommendation(Base):
    __tablename__ = "ai_recommendations"

    recommendationId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    type = Column(String(50), nullable=False) # "DailyTip", "AdaptiveReminder", "HydrationDiet", "PreventiveFootCare"
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    reason = Column(Text, nullable=True)      # Explainable reasoning grounding
    createdAt = Column(DateTime, default=datetime.utcnow)
    isRead = Column(Boolean, default=False)

    patient = relationship("Patient", back_populates="recommendations")
