import os
import pytest
from datetime import datetime
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.core.database import Base, get_db
from backend.app.core.seed import seed_database
from backend.app.main import app
from backend.app.models.user import Patient, Caregiver
from backend.app.models.medication import Medication
from backend.app.services.wound_vision import screen_wound_image, check_image_quality
from backend.app.services.adaptive_engine import calculate_adherence_analytics, generate_adaptive_reminder_insights
from PIL import Image

client = TestClient(app)

def test_root_endpoint():
    res = client.get("/")
    assert res.status_code == 200
    assert res.json()["status"] == "online"

def test_get_patients():
    res = client.get("/api/v1/auth/patients")
    assert res.status_code == 200
    data = res.json()
    assert len(data) >= 1
    assert data[0]["name"] == "Kalyani Ramanathan"

def test_medication_schedule():
    res = client.get("/api/v1/medications/patient/1/today-schedule")
    assert res.status_code == 200
    data = res.json()
    assert len(data) >= 3
    names = [m["name"] for m in data]
    assert "Metformin HCl" in names
    assert "Glimepiride" in names

def test_adherence_analytics_and_adaptive_engine():
    res = client.get("/api/v1/adherence/patient/1/analytics")
    assert res.status_code == 200
    data = res.json()
    assert data["patientId"] == 1
    assert data["totalScheduled"] > 0
    assert data["averageDelayMinutes"] > 0

    # Test Adaptive Insights
    res_insights = client.get("/api/v1/adaptive/patient/1/reminder-insights")
    assert res_insights.status_code == 200
    insights = res_insights.json()
    assert len(insights) >= 1
    # Check that Metformin delay was detected
    metformin_insight = next((i for i in insights if "Metformin" in i["medicationName"]), None)
    assert metformin_insight is not None
    assert metformin_insight["typicalDelayMinutes"] >= 20

def test_hydration_tracking():
    # Test logging 1 glass
    res = client.post("/api/v1/hydration/log", json={"patientId": 1, "amountML": 250})
    assert res.status_code == 200
    data = res.json()
    assert data["waterIntakeML"] >= 250
    assert data["glassesCount"] >= 1

def test_caregiver_portal_and_alerts():
    res = client.get("/api/v1/caregiver/1/alerts")
    assert res.status_code == 200
    alerts = res.json()
    assert len(alerts) >= 1
    assert alerts[0]["alertType"] in ["Repeated Missed Dose", "Concerning Wound Finding"]

def test_health_camps_with_distance():
    res = client.get("/api/v1/health-camps/?lat=12.9716&lon=79.1588")
    assert res.status_code == 200
    camps = res.json()
    assert len(camps) >= 3
    # First camp should have distance calculated
    assert camps[0]["distanceKm"] is not None

def test_wound_screening_pipeline():
    # Create test image
    test_img_path = "/tmp/test_wound_screening.jpg"
    img = Image.new("RGB", (200, 200), color=(210, 100, 90))
    img.save(test_img_path)

    # Test screening function directly
    result = screen_wound_image(test_img_path)
    assert "predictedClass" in result
    assert "confidenceScore" in result
    assert "urgencyLevel" in result
    assert len(result["referenceMatches"]) >= 1

    # Test API upload
    with open(test_img_path, "rb") as f:
        res = client.post(
            "/api/v1/wound/screen",
            data={"patientId": 1, "notes": "Automated unit test screening"},
            files={"file": ("test.jpg", f, "image/jpeg")}
        )
    assert res.status_code == 200
    api_res = res.json()
    assert api_res["patientId"] == 1
    assert "screeningId" in api_res
    assert api_res["clinicalDisclaimer"] is not None
