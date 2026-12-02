from datetime import datetime, timedelta
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from sqlalchemy import func
from backend.app.models.medication import Medication, AdherenceRecord
from backend.app.models.user import Patient

def calculate_adherence_analytics(patient_id: int, db: Session) -> Dict[str, Any]:
    """
    Computes statistical adherence metrics and identifies behavioral patterns.
    """
    records = (
        db.query(AdherenceRecord)
        .filter(AdherenceRecord.patientId == patient_id)
        .order_by(AdherenceRecord.dateTime.desc())
        .limit(30)
        .all()
    )

    total = len(records)
    if total == 0:
        return {
            "patientId": patient_id,
            "totalScheduled": 0,
            "takenCount": 0,
            "delayedCount": 0,
            "missedCount": 0,
            "adherenceRate": 100.0,
            "averageDelayMinutes": 0.0,
            "consecutiveMisses": 0,
            "escalationTriggered": False,
            "statusLabel": "New Patient"
        }

    taken_count = sum(1 for r in records if r.response == "Taken")
    delayed_count = sum(1 for r in records if r.response == "Delayed")
    missed_count = sum(1 for r in records if r.response == "Missed")

    # Adherence rate calculation (taken + delayed counts as administered, missed is non-adherence)
    adherence_rate = round(((taken_count + (0.5 * delayed_count)) / total) * 100.0, 1)

    # Average delay latency
    delays = [r.responseLatencyMinutes for r in records if r.responseLatencyMinutes > 0]
    avg_delay = round(sum(delays) / len(delays), 1) if delays else 0.0

    # Consecutive misses from the most recent records
    consecutive_misses = 0
    for r in records:
        if r.response == "Missed":
            consecutive_misses += 1
        else:
            break

    status_label = "Excellent"
    if adherence_rate < 70.0 or consecutive_misses >= 2:
        status_label = "At Risk"
    elif adherence_rate < 85.0 or avg_delay > 30.0:
        status_label = "Moderate"

    return {
        "patientId": patient_id,
        "totalScheduled": total,
        "takenCount": taken_count,
        "delayedCount": delayed_count,
        "missedCount": missed_count,
        "adherenceRate": adherence_rate,
        "averageDelayMinutes": avg_delay,
        "consecutiveMisses": consecutive_misses,
        "escalationTriggered": consecutive_misses >= 2 or adherence_rate < 70.0,
        "statusLabel": status_label
    }

def generate_adaptive_reminder_insights(patient_id: int, db: Session) -> List[Dict[str, Any]]:
    """
    Analyzes medication-specific response delays to propose adaptive schedules.
    """
    medications = db.query(Medication).filter(
        Medication.patientId == patient_id,
        Medication.isActive == True
    ).all()

    insights = []
    for med in medications:
        med_records = (
            db.query(AdherenceRecord)
            .filter(
                AdherenceRecord.patientId == patient_id,
                AdherenceRecord.medicationId == med.medicationId
            )
            .order_by(AdherenceRecord.dateTime.desc())
            .limit(10)
            .all()
        )

        if not med_records:
            continue

        delays = [r.responseLatencyMinutes for r in med_records if r.response == "Delayed"]
        misses = sum(1 for r in med_records if r.response == "Missed")
        avg_delay = int(sum(delays) / len(delays)) if delays else 0

        # Pattern 1: Habitual delay (e.g. consistently taking meds 30-45 mins late)
        if avg_delay >= 20:
            current_time = med.schedule.split(",")[0].strip() if med.schedule else "08:00"
            try:
                dt = datetime.strptime(current_time, "%H:%M")
                shifted = (dt + timedelta(minutes=avg_delay)).strftime("%H:%M")
            except Exception:
                shifted = "Adaptive +30m"

            insights.append({
                "medicationId": med.medicationId,
                "medicationName": med.name,
                "currentScheduledTime": current_time,
                "suggestedShiftedTime": shifted,
                "typicalDelayMinutes": avg_delay,
                "recommendedStrategy": f"Shift notification by +{avg_delay} mins to align with patient's meal routine.",
                "reasoning": f"Patient consistently takes {med.name} an average of {avg_delay} minutes after initial reminder. Shifting matches their natural schedule and prevents alert dismissal."
            })
        # Pattern 2: Recurrent evening/morning misses
        elif misses >= 2:
            insights.append({
                "medicationId": med.medicationId,
                "medicationName": med.name,
                "currentScheduledTime": med.schedule,
                "suggestedShiftedTime": None,
                "typicalDelayMinutes": avg_delay,
                "recommendedStrategy": "Enable high-volume audio chime & 15-minute persistent snooze reminder.",
                "reasoning": f"{med.name} was missed {misses} times recently. A more assertive audio chime ensures notice."
            })

    return insights
