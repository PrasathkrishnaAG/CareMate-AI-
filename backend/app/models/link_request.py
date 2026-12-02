"""
CareMate AI — LinkRequest model
Tracks a patient's request to connect to a caregiver.
Status lifecycle:  pending → approved | rejected | cancelled
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.core.database import Base


class LinkRequest(Base):
    __tablename__ = "link_requests"

    requestId   = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId   = Column(Integer, ForeignKey("patients.patientId"), nullable=False, index=True)
    caregiverId = Column(Integer, ForeignKey("caregivers.caregiverId"), nullable=False, index=True)

    # "pending" | "approved" | "rejected" | "cancelled"
    status      = Column(String(20), nullable=False, default="pending")
    # "patient" | "caregiver"
    initiatedBy = Column(String(20), nullable=False, default="patient")
    message     = Column(Text, nullable=True)          # optional note from sender
    createdAt   = Column(DateTime, default=datetime.utcnow)
    respondedAt = Column(DateTime, nullable=True)      # when other party acted

    # Relationships (for easy joins)
    patient   = relationship("Patient",   foreign_keys=[patientId])
    caregiver = relationship("Caregiver", foreign_keys=[caregiverId])
