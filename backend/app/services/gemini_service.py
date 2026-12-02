import os
import json
from datetime import datetime, date
from typing import Dict, Any, List
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.models.user import Patient
from backend.app.models.medication import Medication, AdherenceRecord
from backend.app.models.lifestyle import HydrationRecord, Lifestyle
from backend.app.models.appointment import Appointment
from backend.app.models.wound import WoundScreening
from backend.app.services.adaptive_engine import calculate_adherence_analytics, generate_adaptive_reminder_insights

def get_patient_health_summary(patient_id: int, db: Session) -> Dict[str, Any]:
    """Aggregates multi-source context for Gemini reasoning."""
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient:
        return {}

    # Adherence
    analytics = calculate_adherence_analytics(patient_id, db)
    
    # Hydration
    today_hydration = (
        db.query(HydrationRecord)
        .filter(HydrationRecord.patientId == patient_id, HydrationRecord.date == date.today())
        .first()
    )
    water_intake = today_hydration.waterIntakeML if today_hydration else 750
    water_target = today_hydration.targetML if today_hydration else 2000

    # Upcoming Appointments
    next_apt = (
        db.query(Appointment)
        .filter(Appointment.patientId == patient_id, Appointment.status == "Upcoming")
        .order_by(Appointment.dateTime.asc())
        .first()
    )

    # Latest Wound Screening
    latest_wound = (
        db.query(WoundScreening)
        .filter(WoundScreening.patientId == patient_id)
        .order_by(WoundScreening.screeningDate.desc())
        .first()
    )

    # Active Medications
    meds = db.query(Medication).filter(Medication.patientId == patient_id, Medication.isActive == True).all()

    return {
        "name": patient.name,
        "age": patient.age,
        "diabetesInfo": patient.diabetesInfo or "Type 2 Diabetes Mellitus",
        "adherenceRate": analytics["adherenceRate"],
        "consecutiveMisses": analytics["consecutiveMisses"],
        "statusLabel": analytics["statusLabel"],
        "waterIntakeML": water_intake,
        "waterTargetML": water_target,
        "activeMedications": [f"{m.name} ({m.dosage}, {m.schedule})" for m in meds],
        "nextAppointment": f"{next_apt.doctorName} on {next_apt.dateTime.strftime('%Y-%m-%d %H:%M')}" if next_apt else "None scheduled",
        "latestWoundStatus": f"{latest_wound.predictedClass} (Urgency: {latest_wound.urgencyLevel})" if latest_wound else "No recent wound logged"
    }

def generate_daily_guidance_with_gemini(patient_id: int, db: Session) -> Dict[str, Any]:
    """
    Generates personalized, explainable preventive-care guidance using Gemini.
    Falls back gracefully to intelligent deterministic clinical synthesis if API key is not provided.
    """
    context = get_patient_health_summary(patient_id, db)
    adaptive_insights = generate_adaptive_reminder_insights(patient_id, db)
    analytics = calculate_adherence_analytics(patient_id, db)

    # Calculate overall holistic health score (0-100)
    adherence_weight = analytics["adherenceRate"] * 0.5
    hydration_weight = min(1.0, (context.get("waterIntakeML", 1000) / max(1, context.get("waterTargetML", 2000)))) * 30
    appointment_weight = 20 if context.get("nextAppointment") != "None scheduled" else 10
    health_score = int(min(100, adherence_weight + hydration_weight + appointment_weight))

# Daily rotating diabetes self-care guidance catalog (7-day comprehensive cycle x 4 time slots)
DAILY_CARE_PATTERNS = {
    0: {  # Monday
        "dayName": "Monday",
        "theme": "Mindful Routine & Gentle Start",
        "greetings": {
            "Morning": "Good morning, {name}! Wishing you a wonderful, energized start to your Monday. Remember to take your morning medication with a lukewarm glass of water after breakfast to keep your glucose steady throughout the day.",
            "Afternoon": "Good afternoon, {name}! Hope your Monday is going smoothly. Take a moment to hydrate with fresh water and enjoy a light, balanced meal to sustain your energy.",
            "Evening": "Good evening, {name}! You have managed your Monday with care. Take a calm 15-minute stroll or gentle stretches before dinner, and prepare for your evening medication on time.",
            "Night": "Restful night, {name}! Sound sleep is vital for healthy insulin sensitivity. Ensure your feet are cozy, take any scheduled nighttime dose, and rest peacefully."
        },
        "diet": "Start the week with high-fiber vitality: Warm oats with a dash of cinnamon, or whole-grain chapati with mixed vegetable sambar. Avoid refined sugar in your morning beverage.",
        "footCare": "Sole Inspection Monday: Use a small hand mirror or ask a family member to check the soles of your feet for any subtle redness, calluses, or dry cracking."
    },
    1: {  # Tuesday
        "dayName": "Tuesday",
        "theme": "Active Circulation & Plant Nutrition",
        "greetings": {
            "Morning": "Good morning, {name}! Happy Tuesday! A bright new day to nourish your health. Take your morning dose as prescribed, and begin the day with a balanced, wholesome breakfast.",
            "Afternoon": "Good afternoon, {name}! Keep your momentum going this Tuesday. If you have been sitting, stand up for a few gentle calf raises to stimulate venous blood flow from your legs.",
            "Evening": "Good evening, {name}! As Tuesday winds down, relax with a soothing cup of caffeine-free herbal tea and check off your evening medication schedule.",
            "Night": "Peaceful night, {name}! Ensure your bedroom is cool and dark. Deep, uninterrupted sleep helps stabilize your morning fasting glucose levels."
        },
        "diet": "Sprout & Protein Tuesday: Steamed green moong sprouts salad with chopped cucumbers, tomatoes, and lemon juice, paired with whole-wheat or multi-grain rotis.",
        "footCare": "Circulation Check Tuesday: Spend 3 to 5 minutes doing seated ankle circles and gentle toe wiggles to promote micro-vascular capillary circulation down to your toes."
    },
    2: {  # Wednesday
        "dayName": "Wednesday",
        "theme": "Mid-Week Balance & Kidney Hydration",
        "greetings": {
            "Morning": "Good morning, {name}! Happy Wednesday! You are halfway through the week. Begin with a refreshing glass of water and your scheduled morning tablet to keep your metabolism balanced.",
            "Afternoon": "Good afternoon, {name}! Mid-week hydration reminder: sip water regularly even if you do not feel thirsty, helping your kidneys flush excess glucose naturally.",
            "Evening": "Good evening, {name}! Unwind from your Wednesday activities. A balanced, early dinner will help keep your nocturnal sugar levels in the optimal target zone.",
            "Night": "Good night, {name}! Wash your feet with lukewarm water, dry thoroughly between the toes, and drift off to a peaceful night's sleep."
        },
        "diet": "Hydrating & Green Wednesday: Nutrient-dense leafy greens (keerai, palak or methi) cooked with yellow lentils (toor or moong dal) and brown or foxtail millet.",
        "footCare": "Between-the-Toes Check Wednesday: Moisture trapped between toes invites fungal maceration. Always pat inter-digital spaces completely dry with a soft clean towel."
    },
    3: {  # Thursday
        "dayName": "Thursday",
        "theme": "Antioxidant Richness & Mindful Calming",
        "greetings": {
            "Morning": "Good morning, {name}! Wishing you a peaceful and productive Thursday. A mindful morning medication routine sets a calm, confident foundation for your day.",
            "Afternoon": "Good afternoon, {name}! Take a refreshing midday breather this Thursday. Pair your lunch with plenty of fresh raw vegetables to slow down carbohydrate absorption.",
            "Evening": "Good evening, {name}! Hope your Thursday was fulfilling. Take your evening dose with dinner and enjoy quality conversation or calming music to lower stress hormones.",
            "Night": "Restful night, {name}! Low cortisol and quality rest support healthy insulin response. Keep a glass of water nearby and rest comfortably."
        },
        "diet": "Antioxidant Thursday: Bitter gourd (karela) lightly pan-sautéed with roasted cumin seeds, or cucumber and mint salad with a bowl of homemade curd or buttermilk (chaas).",
        "footCare": "Footwear Inspection Thursday: Check the inside of your shoes and slippers with your hand for tiny pebbles, torn seams, or rough lining before wearing them."
    },
    4: {  # Friday
        "dayName": "Friday",
        "theme": "Heart-Healthy Continuity & Strength",
        "greetings": {
            "Morning": "Good morning, {name}! Happy Friday! You've maintained great dedication this week. Have a nutritious breakfast, take your morning dose, and greet the weekend with confidence.",
            "Afternoon": "Good afternoon, {name}! Friday afternoon recharge: drink a glass of water and enjoy an energizing, fiber-rich midday snack like roasted chana (Bengal gram) or walnuts.",
            "Evening": "Good evening, {name}! Celebrate a week of healthy habits. Stick to your prescribed dinner and medication timing to maintain your steady glucose progress.",
            "Night": "Good night, {name}! Rest your body and mind after a productive week. Check your feet before bedtime and slip on seamless, non-binding cotton socks if your feet feel cool.",
        },
        "diet": "Heart-Healthy Friday: Vegetable-packed sambar or lentil stew loaded with drumsticks, carrots, and beans, served with steamed red rice or whole-wheat phulkas.",
        "footCare": "Moisture Barrier Friday: Apply moisturizing lotion to your heels and outer foot skin to prevent dry fissures, but avoid applying cream directly between the toes."
    },
    5: {  # Saturday
        "dayName": "Saturday",
        "theme": "Weekend Harmony & Gentle Activity",
        "greetings": {
            "Morning": "Good morning, {name}! Wishing you a wonderful, relaxing Saturday. Weekend routines can shift, so please take a moment to stay consistent with your morning medications.",
            "Afternoon": "Good afternoon, {name}! Enjoy your Saturday leisure. Treat yourself to a nourishing, colorful salad and stay active with light indoor steps or gardening.",
            "Evening": "Good evening, {name}! Hope your Saturday brought pleasant moments. Take your evening dose on time and keep dinner light and fiber-rich.",
            "Night": "Peaceful night, {name}! Relax, unwind, and reflect on your healthy choices today. Tomorrow is another fresh opportunity for wellness."
        },
        "diet": "Clean Weekend Nutrition: Steamed idlis or vegetable upma paired with fresh mint and coriander chutney, rich in polyphenols and low in saturated fats.",
        "footCare": "Never Barefoot Saturday: Even indoors on cool tiled or stone floors, wear cushioned indoor slippers to protect your soles from accidental micro-injuries or stubbed toes."
    },
    6: {  # Sunday
        "dayName": "Sunday",
        "theme": "Peaceful Rejuvenation & Preparation",
        "greetings": {
            "Morning": "Good morning, {name}! Wishing you a serene and blessed Sunday. Take your morning medicine peacefully after a warm, wholesome breakfast with your loved ones.",
            "Afternoon": "Good afternoon, {name}! Relax and rejuvenate this Sunday afternoon. A short 20-minute post-lunch rest is refreshing, but keep moving gently afterward.",
            "Evening": "Good evening, {name}! Prepare with calmness for the week ahead. Organize your medication pillbox for the coming days and verify your doctor appointments.",
            "Night": "Good night, {name}! Sleep soundly knowing you've taken great care of yourself. Wishing you restorative rest and a vibrant week ahead."
        },
        "diet": "Rejuvenation Sunday: Herbal cinnamon and tulsi tea in the morning, followed by a warm bowl of vegetable barley or moong dal khichdi cooked with mild digestive spices.",
        "footCare": "Nail & Edge Sunday: Inspect toenails. If trimming is needed, cut straight across with rounded edges using an emery board, never cutting down into the sensitive skin corners."
    }
}

def resolve_time_of_day(hour: int) -> str:
    """Categorizes the hour into clinical care time slots."""
    if 5 <= hour < 12:
        return "Morning"
    elif 12 <= hour < 17:
        return "Afternoon"
    elif 17 <= hour < 21:
        return "Evening"
    else:
        return "Night"

def generate_daily_guidance_with_gemini(patient_id: int, db: Session) -> Dict[str, Any]:
    """
    Generates personalized, explainable preventive-care guidance using Gemini.
    Falls back gracefully to intelligent deterministic clinical synthesis if API key is not provided.
    Dynamically adjusts greetings, diet suggestions, and foot care rules daily and by time-of-day.
    """
    context = get_patient_health_summary(patient_id, db)
    adaptive_insights = generate_adaptive_reminder_insights(patient_id, db)
    analytics = calculate_adherence_analytics(patient_id, db)

    # Time of day and date resolution
    now = datetime.now()
    today = date.today()
    hour = now.hour
    time_of_day = resolve_time_of_day(hour)
    weekday_idx = today.weekday() # 0 = Monday, ..., 6 = Sunday
    day_pattern = DAILY_CARE_PATTERNS.get(weekday_idx, DAILY_CARE_PATTERNS[0])
    current_day_name = day_pattern["dayName"]
    patient_name = context.get('name', 'Patient')
    day_subtitle = f"{current_day_name}, {today.strftime('%b %d')} • {time_of_day} Routine"

    # Calculate overall holistic health score (0-100)
    adherence_weight = analytics["adherenceRate"] * 0.5
    hydration_weight = min(1.0, (context.get("waterIntakeML", 1000) / max(1, context.get("waterTargetML", 2000)))) * 30
    appointment_weight = 20 if context.get("nextAppointment") != "None scheduled" else 10
    health_score = int(min(100, adherence_weight + hydration_weight + appointment_weight))

    # Check if live Gemini API key is available
    if settings.GEMINI_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.GEMINI_API_KEY)

            prompt = f"""
You are CareMate AI, an empathetic and clinically safe preventive care assistant for an elderly diabetes patient.
Today is {current_day_name}, {today.strftime('%B %d, %Y')}. The current local time of day is {time_of_day}.
Analyze the following patient context and generate structured daily guidance in JSON format:
Patient Name: {patient_name}
Age: {context.get('age')}
Condition: {context.get('diabetesInfo')}
7-Day Adherence: {context.get('adherenceRate')}% (Missed doses: {context.get('consecutiveMisses')})
Hydration: {context.get('waterIntakeML')}mL / {context.get('waterTargetML')}mL
Active Medications: {', '.join(context.get('activeMedications', []))}
Wound Screening: {context.get('latestWoundStatus')}
Next Appointment: {context.get('nextAppointment')}

Requirements:
- Greet warmly by acknowledging {current_day_name} and the {time_of_day}.
- Keep tone pleasant, respectful, and motivating for an elderly individual.
- Suggest a creative, healthy diet idea suitable for diabetes and different from yesterday.
- Provide a practical diabetic foot care tip.

Return ONLY valid JSON matching this schema:
{{
  "dailyTip": "string (encouraging, pleasant greeting and care tip mentioning {current_day_name} and {time_of_day})",
  "dietSuggestion": "string (low glycemic index, easy to prepare meal idea)",
  "footCareTip": "string (inspection, moisturizing, avoiding bare feet)",
  "overallStatus": "string (e.g., 'On Track' or 'Action Needed')"
}}
Do NOT include medical diagnosis or prescribe medicine modifications.
"""
            response = client.models.generate_content(
                model=settings.GEMINI_MODEL,
                contents=prompt
            )
            text_response = response.text.strip()
            if text_response.startswith("```json"):
                text_response = text_response[7:-3].strip()
            elif text_response.startswith("```"):
                text_response = text_response[3:-3].strip()

            data = json.loads(text_response)
            return {
                "patientId": patient_id,
                "date": today.isoformat(),
                "healthScore": health_score,
                "overallStatus": data.get("overallStatus", analytics["statusLabel"]),
                "dailyTip": data.get("dailyTip", ""),
                "dietSuggestion": data.get("dietSuggestion", day_pattern["diet"]),
                "hydrationTargetML": context.get("waterTargetML", 2000),
                "footCareTip": data.get("footCareTip", day_pattern["footCare"]),
                "adaptiveInsights": adaptive_insights,
                "disclaimer": "AI-generated preventive health guidance. Not a substitute for physician advice.",
                "dayOfWeek": current_day_name,
                "timeOfDay": time_of_day,
                "daySubtitle": day_subtitle
            }
        except Exception:
            # Fallback to deterministic expert rule synthesis
            pass

    # Intelligent deterministic expert synthesis (day & time-of-day customized)
    greeting_template = day_pattern["greetings"].get(time_of_day, day_pattern["greetings"]["Morning"])
    tip = greeting_template.format(name=patient_name)

    if analytics["consecutiveMisses"] > 0:
        tip = (
            f"Good {time_of_day.lower()}, {patient_name}! Happy {current_day_name}. "
            "A gentle care check-in: We noticed your recent dose was missed. "
            "Please check your medication box or contact your caregiver so we can keep your sugar steady!"
        )

    diet = day_pattern["diet"]
    foot_tip = day_pattern["footCare"]

    return {
        "patientId": patient_id,
        "date": today.isoformat(),
        "healthScore": health_score,
        "overallStatus": analytics["statusLabel"],
        "dailyTip": tip,
        "dietSuggestion": diet,
        "hydrationTargetML": context.get("waterTargetML", 2000),
        "footCareTip": foot_tip,
        "adaptiveInsights": adaptive_insights,
        "disclaimer": "AI-generated preventive health guidance. Not a substitute for physician advice.",
        "dayOfWeek": current_day_name,
        "timeOfDay": time_of_day,
        "daySubtitle": day_subtitle
    }
