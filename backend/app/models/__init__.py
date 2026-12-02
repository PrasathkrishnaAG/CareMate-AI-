from backend.app.core.database import Base
from backend.app.models.user import Patient, Caregiver
from backend.app.models.medication import Medication, AdherenceRecord
from backend.app.models.lifestyle import Lifestyle, HydrationRecord
from backend.app.models.appointment import Appointment
from backend.app.models.wound import WoundScreening
from backend.app.models.alert import CaregiverAlert, AIRecommendation
from backend.app.models.health_camp import HealthCamp, SystemLog, UserInteraction
from backend.app.models.link_request import LinkRequest

__all__ = [
    "Base",
    "Patient",
    "Caregiver",
    "Medication",
    "AdherenceRecord",
    "Lifestyle",
    "HydrationRecord",
    "Appointment",
    "WoundScreening",
    "CaregiverAlert",
    "AIRecommendation",
    "HealthCamp",
    "SystemLog",
    "UserInteraction",
    "LinkRequest",
]
