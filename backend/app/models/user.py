from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from backend.app.core.database import Base

class Caregiver(Base):
    __tablename__ = "caregivers"

    caregiverId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    relation = Column(String(50), nullable=False)  # e.g., Son, Daughter, Nurse
    phone = Column(String(20), nullable=False)
    email = Column(String(100), nullable=False, unique=True, index=True)
    address = Column(String(255), nullable=True)
    passwordHash = Column(String(255), nullable=True)   # null = legacy / seeded rows
    isActive = Column(Boolean, default=True)
    createdAt = Column(DateTime, default=datetime.utcnow)

    # Relationships
    patients = relationship("Patient", back_populates="caregiver")
    alerts = relationship("CaregiverAlert", back_populates="caregiver")


class Patient(Base):
    __tablename__ = "patients"

    patientId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)
    height = Column(Float, nullable=True)  # in cm
    weight = Column(Float, nullable=True)  # in kg
    diabetesInfo = Column(Text, nullable=True)
    email = Column(String(100), nullable=True, unique=True, index=True)
    passwordHash = Column(String(255), nullable=True)   # null = legacy / seeded rows
    isActive = Column(Boolean, default=True)
    createdAt = Column(DateTime, default=datetime.utcnow)
    caregiverId = Column(Integer, ForeignKey("caregivers.caregiverId"), nullable=True)

    # Relationships
    caregiver = relationship("Caregiver", back_populates="patients")
    medications = relationship("Medication", back_populates="patient", cascade="all, delete-orphan")
    adherence_records = relationship("AdherenceRecord", back_populates="patient", cascade="all, delete-orphan")
    lifestyle_records = relationship("Lifestyle", back_populates="patient", cascade="all, delete-orphan")
    hydration_records = relationship("HydrationRecord", back_populates="patient", cascade="all, delete-orphan")
    appointments = relationship("Appointment", back_populates="patient", cascade="all, delete-orphan")
    wound_screenings = relationship("WoundScreening", back_populates="patient", cascade="all, delete-orphan")
    recommendations = relationship("AIRecommendation", back_populates="patient", cascade="all, delete-orphan")
    alerts = relationship("CaregiverAlert", back_populates="patient", cascade="all, delete-orphan")
