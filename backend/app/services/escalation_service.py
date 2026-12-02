from datetime import datetime, timedelta
from typing import Optional, Tuple
from sqlalchemy.orm import Session
from backend.app.models.user import Patient, Caregiver
from backend.app.models.medication import AdherenceRecord
from backend.app.models.alert import CaregiverAlert
from backend.app.models.health_camp import SystemLog
from backend.app.core.config import settings

def check_and_trigger_medication_escalation(
    patient_id: int, 
    db: Session
) -> Tuple[bool, Optional[CaregiverAlert]]:
    """
    Evaluates recent adherence records for repeated missed doses.
    Triggers caregiver notification if consecutive misses >= limit.
    """
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient or not patient.caregiverId:
        return False, None

    # Fetch last 5 adherence records ordered by dateTime descending
    recent_records = (
        db.query(AdherenceRecord)
        .filter(AdherenceRecord.patientId == patient_id)
        .order_by(AdherenceRecord.dateTime.desc())
        .limit(5)
        .all()
    )

    consecutive_misses = 0
    for rec in recent_records:
        if rec.response == "Missed":
            consecutive_misses += 1
        else:
            break

    if consecutive_misses >= settings.ESCALATION_CONSECUTIVE_MISS_LIMIT:
        # Check if an unread alert already exists to prevent alert fatigue
        existing_alert = (
            db.query(CaregiverAlert)
            .filter(
                CaregiverAlert.patientId == patient_id,
                CaregiverAlert.alertType == "Repeated Missed Dose",
                CaregiverAlert.status == "Unread"
            )
            .first()
        )

        if not existing_alert:
            message = (
                f"Alert: {patient.name} has missed {consecutive_misses} consecutive prescribed medication doses. "
                f"Please check in with them to ensure regular adherence."
            )
            new_alert = CaregiverAlert(
                caregiverId=patient.caregiverId,
                patientId=patient_id,
                alertType="Repeated Missed Dose",
                severity="Critical" if consecutive_misses > 2 else "Warning",
                message=message,
                status="Unread",
                createdAt=datetime.utcnow()
            )
            db.add(new_alert)

            # Log system escalation event
            log = SystemLog(
                userId=patient_id,
                module="EscalationService",
                action="CAREGIVER_ESCALATION_DISPATCHED",
                details=f"Consecutive misses: {consecutive_misses}. Alert sent to caregiver #{patient.caregiverId}."
            )
            db.add(log)
            db.commit()
            db.refresh(new_alert)
            return True, new_alert

    return False, None

def trigger_wound_concern_escalation(
    patient_id: int, 
    predicted_class: str, 
    urgency_level: str, 
    db: Session
) -> Optional[CaregiverAlert]:
    """
    Triggers caregiver notification if wound screening identifies high urgency.
    """
    if urgency_level not in ["High", "Critical"]:
        return None

    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient or not patient.caregiverId:
        return None

    message = (
        f"Health Alert: Recent foot screening for {patient.name} indicated potential '{predicted_class}' "
        f"with {urgency_level} urgency. Timely medical evaluation is recommended to prevent complications."
    )

    alert = CaregiverAlert(
        caregiverId=patient.caregiverId,
        patientId=patient_id,
        alertType="Concerning Wound Finding",
        severity="Critical" if urgency_level == "Critical" else "Warning",
        message=message,
        status="Unread",
        createdAt=datetime.utcnow()
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert

def trigger_immediate_missed_medication_alert(
    patient_id: int,
    medication_name: str,
    scheduled_time: str,
    db: Session
) -> Optional[CaregiverAlert]:
    """
    Triggers an immediate high-priority alert to the caregiver when a patient marks 'Not Taken'.
    """
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient or not patient.caregiverId:
        return None

    message = (
        f"Urgent Notice: {patient.name} has not taken their prescribed medication '{medication_name}' ({scheduled_time}). "
        f"Please check in with them promptly to support timely adherence."
    )

    alert = CaregiverAlert(
        caregiverId=patient.caregiverId,
        patientId=patient_id,
        alertType="Missed Medication Dose",
        severity="Warning",
        message=message,
        status="Unread",
        createdAt=datetime.utcnow()
    )
    db.add(alert)

    log = SystemLog(
        userId=patient_id,
        module="EscalationService",
        action="IMMEDIATE_MISSED_DOSE_ALERT",
        details=f"Patient missed {medication_name}. Alert dispatched to Caregiver #{patient.caregiverId}."
    )
    db.add(log)
    db.commit()
    db.refresh(alert)
    return alert

