from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.core.database import Base

class Appointment(Base):
    __tablename__ = "appointments"

    appointmentId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    doctorName = Column(String(100), nullable=False)
    dateTime = Column(DateTime, nullable=False)
    purpose = Column(String(255), nullable=False) # e.g. "Diabetic Foot & Blood Sugar Routine Checkup"
    status = Column(String(50), default="Upcoming") # "Upcoming", "Completed", "Missed"
    notes = Column(Text, nullable=True)

    patient = relationship("Patient", back_populates="appointments")
