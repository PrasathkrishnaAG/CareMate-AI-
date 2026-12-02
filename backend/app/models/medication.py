from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.core.database import Base

class Medication(Base):
    __tablename__ = "medications"

    medicationId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    name = Column(String(100), nullable=False)
    dosage = Column(String(50), nullable=False)       # e.g., "500 mg", "10 units"
    schedule = Column(String(100), nullable=False)    # e.g., "08:00, 20:00"
    frequency = Column(String(50), nullable=False)   # e.g., "Twice Daily", "Once Daily"
    instructions = Column(String(255), nullable=True) # e.g., "Take after breakfast"
    mealTiming = Column(String(50), default="After Meal") # Before Meal, After Meal, With Food
    isActive = Column(Boolean, default=True)
    createdAt = Column(DateTime, default=datetime.utcnow)

    # Relationships
    patient = relationship("Patient", back_populates="medications")
    adherence_records = relationship("AdherenceRecord", back_populates="medication", cascade="all, delete-orphan")


class AdherenceRecord(Base):
    __tablename__ = "adherence_records"

    recordId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    medicationId = Column(Integer, ForeignKey("medications.medicationId"), nullable=False)
    dateTime = Column(DateTime, nullable=False)              # Scheduled dose time
    actualTakenTime = Column(DateTime, nullable=True)        # Exact time recorded
    response = Column(String(20), nullable=False)            # "Taken", "Delayed", "Missed"
    status = Column(String(50), default="Logged")            # "On-Time", "Late", "Escalated"
    notes = Column(Text, nullable=True)                      # e.g. "Forgot while traveling"
    responseLatencyMinutes = Column(Integer, default=0)      # Minutes between schedule & response

    # Relationships
    patient = relationship("Patient", back_populates="adherence_records")
    medication = relationship("Medication", back_populates="adherence_records")
