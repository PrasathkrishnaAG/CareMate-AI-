from datetime import datetime, date, timedelta
from sqlalchemy.orm import Session

from backend.app.models.user import Patient, Caregiver
from backend.app.models.medication import Medication, AdherenceRecord
from backend.app.models.lifestyle import Lifestyle, HydrationRecord
from backend.app.models.appointment import Appointment
from backend.app.models.health_camp import HealthCamp
from backend.app.models.wound import WoundScreening
from backend.app.models.alert import CaregiverAlert
from backend.app.core.auth_utils import hash_password

def seed_database(db: Session):
    """Populates realistic demonstration data if database is empty."""
    # Check if patient already exists
    if db.query(Patient).first():
        return

    print("Seeding initial CareMate AI demonstration data...")

    # 1. Create Caregiver
    caregiver = Caregiver(
        name="Rajesh Ramanathan",
        relation="Son",
        phone="+91 98765 43210",
        email="rajesh@caremate.demo",
        address="14 Gandhi Nagar, Katpadi, Vellore",
        passwordHash=hash_password("Caregiver@123")
    )
    db.add(caregiver)
    db.commit()
    db.refresh(caregiver)

    # 2. Create Elderly Patient
    patient = Patient(
        name="Kalyani Ramanathan",
        age=68,
        gender="Female",
        height=158.0,
        weight=66.5,
        diabetesInfo="Type 2 Diabetes (11 years). Last HbA1c: 7.8%. Mild peripheral neuropathy.",
        email="kalyani@caremate.demo",
        passwordHash=hash_password("Patient@123"),
        caregiverId=caregiver.caregiverId
    )
    db.add(patient)
    db.commit()
    db.refresh(patient)

    # 3. Create Prescribed Diabetes Medications
    med1 = Medication(
        patientId=patient.patientId,
        name="Metformin HCl (Glycomet)",
        dosage="500 mg",
        schedule="08:30, 20:30",
        frequency="Twice Daily",
        instructions="Take with water immediately after breakfast and dinner to lower blood glucose",
        mealTiming="After Meal",
        isActive=True
    )
    med2 = Medication(
        patientId=patient.patientId,
        name="Glimepiride (Amaryl)",
        dosage="1 mg",
        schedule="08:00",
        frequency="Once Daily (Morning)",
        instructions="Take 15 minutes before morning breakfast to stimulate natural insulin",
        mealTiming="Before Breakfast",
        isActive=True
    )
    med3 = Medication(
        patientId=patient.patientId,
        name="Vildagliptin (Galvus)",
        dosage="50 mg",
        schedule="13:30",
        frequency="Once Daily (Lunch)",
        instructions="Take with afternoon lunch for post-prandial glycemic control",
        mealTiming="With Lunch",
        isActive=True
    )
    med4 = Medication(
        patientId=patient.patientId,
        name="Methylcobalamin (Neurobion B12)",
        dosage="1500 mcg",
        schedule="14:00",
        frequency="Once Daily (Afternoon)",
        instructions="Take after lunch to relieve diabetic foot numbness and nerve tingling",
        mealTiming="After Lunch",
        isActive=True
    )
    med5 = Medication(
        patientId=patient.patientId,
        name="Atorvastatin (Lipitor)",
        dosage="10 mg",
        schedule="21:30",
        frequency="Once Daily (Bedtime)",
        instructions="Take at night for diabetic vascular and heart attack prevention",
        mealTiming="Before Sleep",
        isActive=True
    )
    db.add_all([med1, med2, med3, med4, med5])
    db.commit()
    db.refresh(med1)
    db.refresh(med2)
    db.refresh(med3)
    db.refresh(med4)
    db.refresh(med5)

    # 4. Generate 14 days of realistic adherence logs
    now = datetime.utcnow()
    for i in range(14, 0, -1):
        log_date = now - timedelta(days=i)
        
        # Morning dose (Metformin) - Patient usually takes 35 mins late (08:35 instead of 08:00)
        db.add(AdherenceRecord(
            patientId=patient.patientId,
            medicationId=med1.medicationId,
            dateTime=log_date.replace(hour=8, minute=0, second=0),
            actualTakenTime=log_date.replace(hour=8, minute=35, second=0),
            response="Delayed",
            status="Late",
            notes="Breakfast was delayed",
            responseLatencyMinutes=35
        ))

        # Morning dose (Glimepiride)
        db.add(AdherenceRecord(
            patientId=patient.patientId,
            medicationId=med2.medicationId,
            dateTime=log_date.replace(hour=8, minute=0, second=0),
            actualTakenTime=log_date.replace(hour=8, minute=5, second=0),
            response="Taken",
            status="On-Time",
            notes="Taken before breakfast",
            responseLatencyMinutes=5
        ))

        # Afternoon dose (Vildagliptin 50mg)
        db.add(AdherenceRecord(
            patientId=patient.patientId,
            medicationId=med3.medicationId,
            dateTime=log_date.replace(hour=13, minute=30, second=0),
            actualTakenTime=log_date.replace(hour=13, minute=35, second=0),
            response="Taken",
            status="On-Time",
            notes="Taken with lunch",
            responseLatencyMinutes=5
        ))

        # Afternoon nerve support (Neurobion B12)
        db.add(AdherenceRecord(
            patientId=patient.patientId,
            medicationId=med4.medicationId,
            dateTime=log_date.replace(hour=14, minute=0, second=0),
            actualTakenTime=log_date.replace(hour=14, minute=5, second=0),
            response="Taken",
            status="On-Time",
            notes="Taken after lunch",
            responseLatencyMinutes=5
        ))

        # Night dose (Atorvastatin) - simulate occasional miss on days 2 and 3 ago
        if i in [2, 3]:
            db.add(AdherenceRecord(
                patientId=patient.patientId,
                medicationId=med5.medicationId,
                dateTime=log_date.replace(hour=21, minute=30, second=0),
                actualTakenTime=None,
                response="Missed",
                status="Missed",
                notes="Patient fell asleep early",
                responseLatencyMinutes=0
            ))
        else:
            db.add(AdherenceRecord(
                patientId=patient.patientId,
                medicationId=med5.medicationId,
                dateTime=log_date.replace(hour=21, minute=30, second=0),
                actualTakenTime=log_date.replace(hour=21, minute=40, second=0),
                response="Taken",
                status="On-Time",
                notes="Taken at bedtime",
                responseLatencyMinutes=10
            ))

    # 5. Hydration Record for today
    today_hydration = HydrationRecord(
        patientId=patient.patientId,
        date=date.today(),
        waterIntakeML=1250,
        targetML=2000,
        notes="5 glasses recorded so far"
    )
    db.add(today_hydration)

    # 6. Upcoming Doctor Appointments
    apt1 = Appointment(
        patientId=patient.patientId,
        doctorName="Dr. K. Arvind (Senior Diabetologist)",
        dateTime=datetime.utcnow() + timedelta(days=5, hours=3),
        purpose="Quarterly HbA1c review and peripheral neuropathy foot check",
        status="Upcoming",
        notes="Remember to bring previous 14-day fasting blood sugar log."
    )
    db.add(apt1)

    # 7. Diabetic Health Camps in Vellore Area
    camp1 = HealthCamp(
        name="Vellore Community Free Diabetic Foot & Retinopathy Camp",
        location="Urban Primary Health Center, Near Old Bus Stand, Vellore",
        latitude=12.9202,
        longitude=79.1333,
        startDate=date.today() + timedelta(days=2),
        endDate=date.today() + timedelta(days=4),
        description="Free screening for diabetic peripheral neuropathy, monofilament testing, and retinal photography by specialists.",
        contact="+91 416 222 3456",
        organizer="Tamil Nadu State Health Mission & Rotary Club"
    )
    camp2 = HealthCamp(
        name="Senior Citizens Preventive Diabetes & Nutrition Awareness Camp",
        location="Katpadi Community Hall, Chittoor Main Road, Katpadi",
        latitude=12.9810,
        longitude=79.1380,
        startDate=date.today() + timedelta(days=6),
        endDate=date.today() + timedelta(days=7),
        description="Personalized diabetic meal planning, diet counseling, and free random blood glucose checkups.",
        contact="+91 416 229 8765",
        organizer="Katpadi Senior Welfare Association"
    )
    camp3 = HealthCamp(
        name="Comprehensive Rural Diabetes Care Outreach",
        location="Community Health Center, Bagayam, Vellore",
        latitude=12.8710,
        longitude=79.1410,
        startDate=date.today() + timedelta(days=10),
        endDate=date.today() + timedelta(days=12),
        description="Comprehensive evaluation of microvascular complications and custom orthotic footwear consultation.",
        contact="+91 416 228 1122",
        organizer="CMC Vellore Outreach Dept"
    )
    db.add_all([camp1, camp2, camp3])

    # 8. Sample Prior Wound Screening
    wound1 = WoundScreening(
        patientId=patient.patientId,
        imagePath="sample_baseline.jpg",
        screeningDate=datetime.utcnow() - timedelta(days=7),
        predictedClass="Intact Healthy Plantar Skin",
        confidenceScore=0.94,
        urgencyLevel="Low",
        screeningResult="Baseline plantar scan showed healthy epidermal barrier with no active erythema or ulceration.",
        referenceMatches="[]",
        notes="Routine weekly checkup"
    )
    db.add(wound1)

    # 9. Caregiver Alert (from the missed doses on days 2 & 3)
    alert1 = CaregiverAlert(
        caregiverId=caregiver.caregiverId,
        patientId=patient.patientId,
        alertType="Repeated Missed Dose",
        severity="Warning",
        message="Notice: Kalyani Ramanathan missed bedtime medication (Atorvastatin 10mg) on recent nights. Gentle reminder dispatched.",
        status="Unread",
        createdAt=datetime.utcnow() - timedelta(days=2, hours=4)
    )
    db.add(alert1)

    db.commit()
    print("CareMate AI demonstration data seeded successfully!")
