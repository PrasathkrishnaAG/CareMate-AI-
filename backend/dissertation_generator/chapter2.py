"""
CareMate AI — Chapter 2: Project Description and Goals
Comprehensive, deeply detailed, and structured according to VIT SWE3004 specifications.
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from .styles import (
    add_chapter_heading, add_h2, add_h3, add_body_p, add_first_p,
    add_bullet_point, add_table_caption, format_p, set_cell_background,
    set_cell_margins, set_table_borders
)

def build_chapter_2(doc):
    add_chapter_heading(doc, 2, "Project Description and Goals")

    add_first_p(
        doc,
        "Managing chronic diabetes in geriatric populations requires continuous, multi-dimensional coordination across pharmacological "
        "adherence, lifestyle regulation, clinical follow-ups, and early complication screening. Existing commercial healthcare applications "
        "frequently treat these responsibilities as disconnected tasks, offering rudimentary reminder clocks or isolated calorie counters. "
        "CareMate AI is designed as a unified, holistic preventive care ecosystem that recognizes the biological, cognitive, and social "
        "realities of elderly individuals. This chapter articulates the comprehensive system description, critically examines existing "
        "approaches and their inherent limitations, details the eleven architectural pillars of the proposed CareMate AI platform, and formally "
        "specifies the functional and non-functional requirements governing the software."
    )

    add_h2(doc, "2.1 Project Overview")
    add_first_p(
        doc,
        "CareMate AI is an intelligent, cross-platform healthcare assistant that unifies senior diabetes self-management and caregiver "
        "collaboration into a cohesive, responsive software architecture. The platform operates on a client-server microservice model, "
        "coupling a high-performance Python FastAPI backend with an accessible, mobile-first React 19 single-page application. The core "
        "philosophy of CareMate AI is rooted in empathetic, adaptive automation: the software adapts to the senior patient rather than forcing "
        "the senior patient to adapt to rigid software constraints."
    )
    add_body_p(
        doc,
        "The system maintains a rich, persistent digital healthcare profile for each enrolled patient, tracking clinical demographics, "
        "active multi-drug regimens, meal schedules, water intake goals, appointment histories, and linked caregiver relationships. Rather than "
        "delivering uniform, unyielding alarms, CareMate AI continuously monitors user interaction patterns, calculating empirical response "
        "latencies for every scheduled dose. An adaptive scheduling engine uses these behavioral insights to optimize reminder timings, "
        "mitigating digital alert fatigue. Concurrently, a dedicated computer vision pipeline enables patients or family members to photograph "
        "suspicious skin lesions on the foot. The image is processed through specialized dermal chrominance filters and evaluated by a retrained "
        "4-block convolutional neural network (RobustDeepCNN) to deliver immediate risk stratification and clinical guidance. Furthermore, "
        "multimodal generative intelligence powered by Google Gemini synthesizes longitudinal adherence, hydration, and screening data into "
        "daily rotating health tips, while a community camp locator provides turn-by-turn Google Maps navigation to nearby free screening outreach camps."
    )

    add_h2(doc, "2.2 Existing Systems and Their Limitations")
    add_first_p(
        doc,
        "To contextualize the necessity of CareMate AI, existing mobile health interventions and diabetic reminder tools were rigorously "
        "analyzed across academic literature and commercial markets. Current solutions generally fall into four paradigms, each exhibiting "
        "severe structural deficiencies when applied to senior populations."
    )

    add_h3(doc, "2.2.1 Static Alarm and Timer-Based Applications")
    add_first_p(
        doc,
        "Standard smartphone reminder applications (such as Apple Reminders, Google Clock, and generic pill alarm utilities like Medisafe or "
        "MyTherapy) operate on rigid, fixed-time triggers. The user configures a static timestamp (e.g., 08:00 AM), and the application emits "
        "an audible alarm at that exact moment. While mechanically functional, this approach completely ignores human domestic variability. "
        "Elderly individuals do not lead laboratory-controlled lives; their waking hours, morning ablutions, and meal preparations fluctuate "
        "daily. When a pre-meal medication alert sounds while the patient is still in the shower or preparing food, the alert is silenced with "
        "the intention of taking the pill later. Due to mild age-related memory decay, the intention is forgotten, resulting in an unrecorded missed "
        "dose. Conversely, if alarms chime incessantly, elderly users experience severe alarm fatigue, eventually disabling notifications or "
        "abandoning the application entirely."
    )

    add_h3(doc, "2.2.2 Isolated Tracking Portals and Fragmented Data Silos")
    add_first_p(
        doc,
        "Commercial mHealth landscapes are heavily fragmented into specialized niche applications. A patient must open one application to log "
        "blood glucose readings, a second utility to record hydration, a third calendar app for doctor appointments, and a fourth portal to "
        "communicate with family members. This fragmentation imposes an insurmountable cognitive hurdle on senior citizens, who must remember "
        "multiple passwords, navigate disparate user interfaces, and reconcile conflicting notification styles. More critically, from a clinical "
        "perspective, this siloing destroys medical context. A treating diabetologist cannot correlate a sudden spike in glycemic volatility "
        "with an unrecorded medication delay or acute dehydration, because the relevant data streams reside in isolated corporate databases."
    )

    add_h3(doc, "2.2.3 Absence of Integrated Early Ulcer Computer Vision")
    add_first_p(
        doc,
        "Diabetic foot ulceration is the single largest contributor to non-traumatic lower-extremity amputations globally. Despite this fact, "
        "virtually no existing medication adherence application integrates automated wound screening computer vision. When elderly patients "
        "develop neuropathy, sensory loss leaves them oblivious to early-stage plantar blisters or erythema. Existing diagnostic tools "
        "require either expensive specialized hospital visits or standalone research algorithms that operate only on pristine benchmark datasets. "
        "When commercial computer vision models are exposed to raw smartphone photos taken in home settings, ambient room clutter, carpet fibers, "
        "bedsheets, and deep cast shadows trigger catastrophic false alarms. Because existing apps provide no accessible mechanism for regular "
        "home-based foot checks, patients present to clinics only after extensive deep-tissue ulceration and necrotic gangrene have taken hold."
    )

    add_h3(doc, "2.2.4 Neglect of Caregiver Escalation and Emergency Channels")
    add_first_p(
        doc,
        "Senior patients living independently often rely on adult children, spouses, or professional caretakers who do not reside in the same "
        "household. Conventional health reminder apps are strictly single-user applications; they log missed doses locally on the device "
        "without communicating the lapse to external support networks. If an elderly individual experiences a hypertensive crisis or skips "
        "insulin doses for three consecutive days, family members remain completely unaware until an emergency hospital admission occurs. "
        "Existing systems lack intelligent, automated escalation protocols that distinguish an isolated minor delay from a dangerous pattern "
        "of sustained non-adherence requiring immediate family intervention."
    )

    add_h2(doc, "2.3 Proposed System Architecture")
    add_first_p(
        doc,
        "CareMate AI resolves these systemic failures by delivering a fully integrated, accessible, and adaptive preventive care ecosystem. "
        "The architecture is organized around eleven functional pillars working in seamless synergy:"
    )

    pillars = [
        ("1. User & Caregiver Profile Management", "Maintains comprehensive demographic data, specific diabetic diagnostic metadata (Type 1, Type 2, gestational), medical histories, linked caregiver contact credentials, and emergency numbers."),
        ("2. Intelligent Medication Scheduling & Confirmation", "Manages complex multi-drug regimens with meal-relative timing constraints (Before Breakfast, After Lunch, At Bedtime). Employs high-contrast cards, dual visual-audio prompts, and one-tap confirmations ('✓ I Took This')."),
        ("3. Lifestyle & Hydration Tracking", "Tracks daily fluid intake against personalized hydration targets (e.g., 2,000 mL). Features senior-friendly one-tap logging (+250 mL water glass buttons) and provides culturally relevant dietary suggestions."),
        ("4. Clinical Appointment Management", "Maintains scheduled visits with diabetologists, podiatrists, and ophthalmologists. Features specialist presets, date/time pickers, and reminder triggers powered by Web Audio synthesizer chimes."),
        ("5. Adherence Analytics & Latency Quantification", "Quantifies medication adherence over rolling 7-day and 14-day intervals. Computes adherence rates, average delay latencies, and identifies non-adherence streaks."),
        ("6. AI-Assisted Diabetic Wound Screening", "Enables optical capture or upload of foot lesion photographs. Integrates image quality validation, localized skin chrominance isolation, and deep convolutional classification into Normal versus Abnormal (Diabetic Ulcer)."),
        ("7. Curated DFU Reference Gallery Retrieval", "Compares uploaded wound features against a curated clinical gallery of verified diabetic ulcers, presenting top-3 visual reference matches with clinical similarity percentages for transparent review."),
        ("8. Longitudinal Wound Screening Audit History", "Persists chronological screening records, confidence metrics, and visual thumbnails in the database, allowing patients and clinicians to audit wound progression or healing trajectories over time."),
        ("9. Adaptive Behavioral Adherence Engine", "Analyzes empirical latency deltas between scheduled and actual confirmation times. Utilizes exponential smoothing to suggest adaptive schedule shifts (+30 min, +45 min) that align alarms with domestic routines."),
        ("10. Automated Caregiver Escalation & Emergency Dispatch", "Monitors adherence patterns and screening outcomes. Triggers high-priority alerts to the caregiver portal when consecutive missed doses (≥2) or high-urgency ulcers are detected, with one-tap emergency calling."),
        ("11. Community Health Camp Locator with Google Maps", "Maintains coordinates of local free diabetic screening and foot-care camps across the district. Uses Haversine distance calculations and Google Maps Universal Intent URLs for real-time turn-by-turn navigation."),
    ]

    for p_title, p_desc in pillars:
        add_bullet_point(doc, p_title, p_desc)

    add_h2(doc, "2.4 Functional Requirements")
    add_first_p(
        doc,
        "Functional requirements formally specify the fundamental capabilities, services, and behavioral transformations that CareMate AI "
        "must execute. Table 2.1 documents the comprehensive functional requirements governing the platform."
    )

    add_table_caption(doc, "2.1", "Functional Requirements Specification (FR-01 to FR-14)")

    fr_data = [
        ("FR-01", "User Authentication & Role Management", "The system shall authenticate patients and caregivers via secure credential verification, providing role-based dashboard access."),
        ("FR-02", "Prescription & Regimen Management", "The system shall allow users and caregivers to create, update, deactivate, and view multi-drug prescription schedules with precise dosages and meal timings."),
        ("FR-03", "Dual-Modal Dose Reminders", "The system shall trigger timely medication notifications utilizing high-contrast visual prompts, Web Audio chimes, and Web Speech synthesized voice instructions."),
        ("FR-04", "One-Tap Adherence Confirmation", "The system shall provide a single-tap confirmation mechanism allowing patients to log doses as 'Taken', 'Delayed' (30m snooze), or 'Missed'."),
        ("FR-05", "Adherence & Latency Analytics", "The system shall compute real-time adherence metrics, including percentage adherence rates, average latency deltas in minutes, and consecutive miss streaks."),
        ("FR-06", "Adaptive Schedule Optimization", "The system shall analyze longitudinal response latencies and dynamically propose shifted reminder schedules that align with observed domestic meal routines."),
        ("FR-07", "Hydration Logging & Guidance", "The system shall enable single-tap logging of water intake (+250 mL) and calculate daily progress against individualized volumetric targets."),
        ("FR-08", "Doctor Appointment Scheduling", "The system shall store clinical consultations with specialist presets (Diabetologist, Podiatrist), triggering countdown alarms prior to scheduled dates."),
        ("FR-09", "Smartphone Camera DFU Capture", "The system shall interface with mobile camera hardware to capture foot photographs, validating minimum image resolution and lighting quality."),
        ("FR-10", "Dermal Chrominance Segmentation", "The system shall segment human skin tissue in RGB/YCbCr color space, isolating anatomical limbs and cropping out background clutter and shadows."),
        ("FR-11", "Physiological Biomarker Quantification", "The system shall analyze pixel-level chromatic distributions to measure raw weeping granulation beds and necrotic eschar non-viable tissue ratios."),
        ("FR-12", "Deep CNN Ulcer Classification", "The system shall evaluate segmented dermal patches using RobustDeepCNN, classifying images as Normal (Low Urgency) or Abnormal Diabetic Ulcer (High Urgency)."),
        ("FR-13", "Multimodal Generative Daily Advice", "The system shall synthesize patient clinical context using Google Gemini 1.5 Flash to generate daily rotating dietary, hydration, and foot care advice."),
        ("FR-14", "Community Camp Proximity & Routing", "The system shall compute geodesic distances to regional health camps and generate Google Maps navigation URLs for direct turn-by-turn routing."),
    ]

    t_fr = doc.add_table(rows=len(fr_data) + 1, cols=3)
    t_fr.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_fr, "D3D3D3")

    hdr_fr = t_fr.rows[0]
    set_cell_background(hdr_fr.cells[0], "003366")
    set_cell_background(hdr_fr.cells[1], "003366")
    set_cell_background(hdr_fr.cells[2], "003366")
    hdr_fr.cells[0].width = Inches(1.1)
    hdr_fr.cells[1].width = Inches(2.2)
    hdr_fr.cells[2].width = Inches(3.2)
    hdr_fr.cells[0].paragraphs[0].add_run("Req. ID").bold = True
    hdr_fr.cells[0].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    hdr_fr.cells[1].paragraphs[0].add_run("Requirement Name").bold = True
    hdr_fr.cells[1].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    hdr_fr.cells[2].paragraphs[0].add_run("Functional Description").bold = True
    hdr_fr.cells[2].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (rid, rname, rdesc) in enumerate(fr_data, start=1):
        row = t_fr.rows[idx]
        if idx % 2 == 1:
            set_cell_background(row.cells[0], "F8FAFC")
            set_cell_background(row.cells[1], "F8FAFC")
            set_cell_background(row.cells[2], "F8FAFC")
        set_cell_margins(row.cells[0], 60, 60, 80, 80)
        set_cell_margins(row.cells[1], 60, 60, 80, 80)
        set_cell_margins(row.cells[2], 60, 60, 80, 80)
        row.cells[0].width = Inches(1.1)
        row.cells[1].width = Inches(2.2)
        row.cells[2].width = Inches(3.2)
        p0 = row.cells[0].paragraphs[0]
        format_p(p0, 1, 1, 1.15)
        p0.add_run(rid).bold = True
        p1 = row.cells[1].paragraphs[0]
        format_p(p1, 1, 1, 1.15)
        p1.add_run(rname).bold = True
        p2 = row.cells[2].paragraphs[0]
        format_p(p2, 1, 1, 1.15)
        p2.add_run(rdesc)

    add_h2(doc, "2.5 Non-Functional Requirements")
    add_first_p(
        doc,
        "Non-functional requirements define the overarching quality attributes, performance benchmarks, safety standards, and architectural "
        "constraints essential for ensuring the system's operational efficacy, reliability, and clinical safety. Table 2.2 delineates these "
        "specifications."
    )

    add_table_caption(doc, "2.2", "Non-Functional Requirements Specification (NFR-01 to NFR-12)")

    nfr_data = [
        ("NFR-01", "Geriatric Usability & Accessibility", "The UI shall adhere to WCAG 2.1 Level AA standards, enforcing high-contrast text ratios (min 4.5:1), large font scales (min 16px), and minimum touch zones of 48x48px."),
        ("NFR-02", "Prompt Response Latency", "Normal API requests (schedule retrieval, dose logs) shall respond within 150 ms; deep learning inference on uploaded wound images shall complete within 500 ms on mobile networks."),
        ("NFR-03", "Transactional Data Reliability", "All medication adherence confirmations and patient records shall be committed transactionally to ACID-compliant SQLite/SQLAlchemy storage, preventing data loss."),
        ("NFR-04", "Security & Role Authorization", "All network traffic shall utilize HTTPS/TLS 1.3 encryption. Passwords shall be hashed via bcrypt, and API endpoints shall enforce strict role-based JWT bearer authentication."),
        ("NFR-05", "Privacy & Data Minimization", "Uploaded wound images shall be processed strictly for clinical feature extraction and stored with randomized identifiers, complying with HIPAA and GDPR medical privacy frameworks."),
        ("NFR-06", "Cross-Platform Portability", "The application shall function identically across mobile operating systems (iOS Safari, Android Chrome, Capacitor APK/IPA) and desktop clinic browsers."),
        ("NFR-07", "Microservice Maintainability", "The codebase shall maintain strict structural separation between frontend presentation, API orchestration, deep learning vision pipelines, and database models."),
        ("NFR-08", "Medical Safety & Non-Diagnosis", "The system shall display explicit disclaimers stating that AI wound evaluations and guidance are for preventive screening and do not replace professional diagnosis."),
        ("NFR-09", "Deterministic Fallback Robustness", "If Google Gemini API quota or network connectivity is unavailable, the system shall seamlessly fall back to intelligent deterministic clinical synthesis."),
        ("NFR-10", "Zero-Cost Universal Navigation", "Google Maps directions shall utilize the Universal Intent API, eliminating recurring third-party API key billing and quota limitations."),
        ("NFR-11", "Extensibility & Scalability", "The architecture shall readily accommodate future multimodal data streams, including continuous glucose monitor (CGM) Bluetooth sync and smart-insole pressure telemetry."),
        ("NFR-12", "Explainability of AI Decisions", "Every wound screening result shall display confidence percentages, ulcer biomarker metrics, and top-3 visual clinical reference matches for explainable clinician verification."),
    ]

    t_nfr = doc.add_table(rows=len(nfr_data) + 1, cols=3)
    t_nfr.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_nfr, "D3D3D3")

    hdr_nfr = t_nfr.rows[0]
    set_cell_background(hdr_nfr.cells[0], "003366")
    set_cell_background(hdr_nfr.cells[1], "003366")
    set_cell_background(hdr_nfr.cells[2], "003366")
    hdr_nfr.cells[0].width = Inches(1.1)
    hdr_nfr.cells[1].width = Inches(2.2)
    hdr_nfr.cells[2].width = Inches(3.2)
    hdr_nfr.cells[0].paragraphs[0].add_run("Req. ID").bold = True
    hdr_nfr.cells[0].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    hdr_nfr.cells[1].paragraphs[0].add_run("Requirement Name").bold = True
    hdr_nfr.cells[1].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    hdr_nfr.cells[2].paragraphs[0].add_run("Quality Specification").bold = True
    hdr_nfr.cells[2].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (rid, rname, rdesc) in enumerate(nfr_data, start=1):
        row = t_nfr.rows[idx]
        if idx % 2 == 1:
            set_cell_background(row.cells[0], "F8FAFC")
            set_cell_background(row.cells[1], "F8FAFC")
            set_cell_background(row.cells[2], "F8FAFC")
        set_cell_margins(row.cells[0], 60, 60, 80, 80)
        set_cell_margins(row.cells[1], 60, 60, 80, 80)
        set_cell_margins(row.cells[2], 60, 60, 80, 80)
        row.cells[0].width = Inches(1.1)
        row.cells[1].width = Inches(2.2)
        row.cells[2].width = Inches(3.2)
        p0 = row.cells[0].paragraphs[0]
        format_p(p0, 1, 1, 1.15)
        p0.add_run(rid).bold = True
        p1 = row.cells[1].paragraphs[0]
        format_p(p1, 1, 1, 1.15)
        p1.add_run(rname).bold = True
        p2 = row.cells[2].paragraphs[0]
        format_p(p2, 1, 1, 1.15)
        p2.add_run(rdesc)

print("Chapter 2 module created successfully.")
