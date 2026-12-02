from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.core.database import Base

class Lifestyle(Base):
    __tablename__ = "lifestyles"

    lifestyleId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    dietPreference = Column(String(50), nullable=True)     # "Vegetarian", "Diabetic Low-GI", etc.
    waterIntakeML = Column(Integer, default=2000)
    activityLevel = Column(String(50), default="Sedentary") # "Sedentary", "Light Walking", "Moderate"
    notes = Column(Text, nullable=True)
    recordDate = Column(Date, default=date.today)

    patient = relationship("Patient", back_populates="lifestyle_records")


class HydrationRecord(Base):
    __tablename__ = "hydration_records"

    hydrationId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patientId = Column(Integer, ForeignKey("patients.patientId"), nullable=False)
    date = Column(Date, default=date.today, nullable=False)
    waterIntakeML = Column(Integer, default=0, nullable=False)
    targetML = Column(Integer, default=2000, nullable=False)
    notes = Column(String(255), nullable=True)

    patient = relationship("Patient", back_populates="hydration_records")
