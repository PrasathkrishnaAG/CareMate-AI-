# CareMate AI — College Review & Viva Defense Guide
**SWE3004 - Software Design and Development Project**  
*Student:* Prasath Krishna AG (22MIS0540)  
*Guide:* Prof. Mohanraj G (VIT Vellore)  

---

## 🎯 1. 3-Minute Live Demo Script for Evaluators

When presenting to your project guide or internal/external examiners, follow this sequence:

### Step 1: Launch the Application
Run `./run_caremate.sh` and open `http://127.0.0.1:5173`. Point out that the application is designed **elderly-first** (high-contrast colors, extra-large touch targets, zero clutter).

### Step 2: Demonstrate "Senior Patient View"
1. **AI Daily Health Guidance:**
   - Show the top Gemini intelligence card.
   - Click the **"Listen"** button to show the Web Speech API Text-to-Speech reading out the daily reminder and diabetic meal tip aloud.
2. **One-Tap Medication Adherence:**
   - Walk through the scheduled pills: *Metformin 500mg*, *Glimepiride 1mg*, *Atorvastatin 10mg*.
   - Click **"✓ I Took This"** on Metformin. Note how the pill turns green with a checkmark and the database logs response latency.
3. **Hydration Tracking:**
   - Tap **"+ 1 Glass of Water (250 mL)"** to demonstrate hydration goal progress.

### Step 3: Demonstrate "AI-Assisted Wound Screening"
1. Switch to the **Wound Check** tab.
2. Upload or take a foot/wound photo.
3. Tap **"Run AI Screening & Retrieval"**:
   - Point out the **Image Quality Assessment** (checking lighting and sharpness).
   - Point out the **Predicted Classification** (e.g., *Pre-Ulcerative Erythema / Grade 0*).
   - Point out the **Curated Reference Dataset Matches** (comparing the image against benchmark diabetic foot ulcer cases using feature similarity).
   - Emphasize the **Medical Safety Disclaimer** (prominently stating that the tool assists preventive screening and does not replace medical doctors).

### Step 4: Demonstrate "Caregiver Portal & Adaptive Intelligence"
1. Click the top right **"Caregiver Portal"** button.
2. Highlight the **Adherence Analytics**: 14-day adherence percentage, average delay time, and total monitored doses.
3. Highlight the **AI Adaptive Behavioral Insights**:
   - Explain: *"The engine observed that my patient consistently takes morning Metformin 35 minutes late because breakfast happens at 8:30 AM instead of 8:00 AM. Rather than irritating the patient with repetitive alerts, the AI recommends shifting the reminder to 8:35 AM."*
4. Highlight **Escalation Notifications**:
   - Show how missing consecutive doses automatically generates an unread alert for the caregiver with an **"Acknowledge"** button.

### Step 5: Nearby Diabetic Health Camps
- Show the **Health Camps** tab with real locations in Vellore (Katpadi, Bagayam, Old Bus Stand) and approximate distance calculations.

---

## 💡 2. Top Viva Questions & Model Answers

### Q1: How does CareMate AI differ from conventional reminder apps like Medisafe or Google Calendar?
> **Answer:** Standard apps use rigid, static alarms that do not learn from human behavior. If an elderly patient regularly has breakfast at 8:30 AM, an 8:00 AM alarm will simply be dismissed or ignored. CareMate AI incorporates an **Adaptive Health Pattern Intelligence Engine** that calculates actual response latency and dynamically personalizes reminder strategies. Furthermore, CareMate AI unifies medication adherence, hydration tracking, caregiver escalation, and image-based diabetic wound screening in a single platform.

### Q2: What is the technical mechanism behind the Diabetic Wound Screening Module?
> **Answer:** The module operates in three distinct phases:
> 1. **Image Preprocessing & Quality Validation:** Verifies pixel brightness and computes spatial gradient variance to ensure the photograph is neither overexposed nor blurry.
> 2. **Reference Dataset Retrieval:** Extracts normalized color and center-weighted spatial feature embeddings, and performs cosine similarity search against a curated reference dataset of diabetic ulcer stages (Intact, Erythema, Superficial Ulcer, Callus breakdown).
> 3. **AI Multimodal Synthesis:** Pairs the retrieved clinical evidence with patient history and Google Gemini to produce explainable guidance and an urgency classification.

### Q3: How do you address Medical Safety and Ethical Considerations?
> **Answer:** CareMate AI is designed strictly as a **preventive-care and decision-support assistant**, not an autonomous diagnostic device. It explicitly adheres to non-functional safety requirements:
> - It does not prescribe medicines or alter dosages.
> - Every AI-generated output includes clear clinical disclaimers advising patients to consult their physician.
> - Any high or critical wound urgency immediately triggers a caregiver notification and urges in-person clinical follow-up.

### Q4: Why did you choose Google Gemini for the Adaptive Engine?
> **Answer:** Gemini supports multimodal reasoning and high context processing. In elderly diabetes care, patient adherence is affected by interconnected factors: hydration levels, recent missed doses, neuropathic symptoms, and meal timings. Gemini can synthesize this multi-dimensional patient history into plain-language, explainable, and empathetic daily health guidance.

### Q5: How does the Caregiver Escalation trigger work?
> **Answer:** The backend monitors incoming adherence logs. When consecutive missed doses reach the predefined threshold ($\ge 2$ missed doses), the system triggers an automatic high-priority `CaregiverAlert` record and logs the escalation in the system audit log, preventing patient neglect.
