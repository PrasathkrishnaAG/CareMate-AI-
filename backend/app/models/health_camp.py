from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text
from backend.app.core.database import Base

class HealthCamp(Base):
    __tablename__ = "health_camps"

    campId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(150), nullable=False)
    location = Column(String(255), nullable=False)       # e.g., "Community Health Center, Katpadi, Vellore"
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    startDate = Column(Date, nullable=False)
    endDate = Column(Date, nullable=False)
    description = Column(Text, nullable=False)           # e.g. "Free Diabetic Retinopathy, Blood Sugar, and Diabetic Foot Screening"
    contact = Column(String(100), nullable=False)        # Phone / Helplines
    organizer = Column(String(100), default="District Health Mission")


class SystemLog(Base):
    __tablename__ = "system_logs"

    logId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    userId = Column(Integer, nullable=True)
    module = Column(String(50), nullable=False)
    action = Column(String(100), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    details = Column(Text, nullable=True)


class UserInteraction(Base):
    __tablename__ = "user_interactions"

    interactionId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    userId = Column(Integer, nullable=False)
    module = Column(String(50), nullable=False)
    action = Column(String(100), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    details = Column(Text, nullable=True)
