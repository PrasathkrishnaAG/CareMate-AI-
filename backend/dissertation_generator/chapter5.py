"""
CareMate AI — Chapter 5: Schedule, Tasks and Milestones
Structured development timeline, 8 sprints, milestone tracking, and risk management.
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from .styles import (
    add_chapter_heading, add_h2, add_h3, add_body_p, add_first_p,
    add_bullet_point, add_table_caption, format_p, set_cell_background,
    set_cell_margins, set_table_borders
)

def build_chapter_5(doc):
    add_chapter_heading(doc, 5, "Schedule, Tasks and Milestones")

    add_first_p(
        doc,
        "Systematic project planning, iterative sprint execution, and disciplined risk management are foundational to the successful "
        "engineering and deployment of medical software. Developing CareMate AI required synchronizing multiple complex technical work streams: "
        "clinical requirement gathering, deep learning dataset curation and model retraining, asynchronous microservice backend architecture, "
        "accessible mobile frontend development, and rigorous four-tier quality assurance testing. This chapter outlines the project development "
        "plan, maps out the eight development sprints, defines the formal project milestones and success criteria, details the testing milestones, "
        "and establishes a clinical and technical risk register with verified mitigations."
    )

    add_h2(doc, "5.1 Project Development Plan")
    add_first_p(
        doc,
        "The project was executed following an Agile-Scrum engineering methodology organized across eight specialized, sequential development sprints "
        "(S1 through S8) spanning from July 2026 to October 2026. Each sprint encompassed clear technical deliverables, automated unit tests, and "
        "clinical review checkpoints."
    )

    add_table_caption(doc, "5.1", "Project Development Plan and 8-Sprint Scheduling")

    sprint_data = [
        ("Sprint 1 (S1)", "Requirement Analysis & Architecture Design", "06 July – 19 July 2026", "Clinical workflow analysis, mapping ADA guidelines to drug classes, relational schema formulation, and high-fidelity wireframing.", "SRS Document, DB Schema, UX Wireframes", "Completed"),
        ("Sprint 2 (S2)", "Backend Microservice Core & Database", "20 July – 02 August 2026", "Building FastAPI core, SQLAlchemy models for Patients, Medications, and Hydration, implementing JWT auth, and seeding test data.", "Operational API Server on Port 8000", "Completed"),
        ("Sprint 3 (S3)", "DFU Dataset Curation & Model Retraining", "03 August – 16 August 2026", "Procuring DFU benchmark patches, collecting 240 realistic skin crops, implementing data augmentations, and training RobustDeepCNN on Apple MPS.", "dfu_model.pth (96.14% Acc), metrics.json", "Completed"),
        ("Sprint 4 (S4)", "Skin ROI & Ulcer Biomarker Vision Pipeline", "17 August – 30 August 2026", "Formulating dermal chrominance segmentation in RGB/YCbCr spaces, implementing granulation and necrotic eschar pixel quantifiers.", "wound_vision.py screening engine", "Completed"),
        ("Sprint 5 (S5)", "Adaptive Behavioral Adherence Engine", "31 August – 13 September 2026", "Implementing latency delta tracking, exponential moving average (EMA) smoothing, consecutive miss detection, and Gemini daily advice pipelines.", "adaptive.py, Caregiver Escalation Service", "Completed"),
        ("Sprint 6 (S6)", "Accessible Mobile Frontend Engineering", "14 September – 27 September 2026", "Building senior-accessible SPA in React 19 and Tailwind CSS, large touch zones, Web Audio chimes, and Web Speech synthesized TTS readouts.", "Patient Home, Wound UI, Dose Reminder", "Completed"),
        ("Sprint 7 (S7)", "Doctor Consultations & Health Camps Locator", "28 September – 11 October 2026", "Engineering consultation booking modal with doctor presets, integrating Google Maps Universal Intent navigation and Haversine distance sorting.", "Appointments.tsx, HealthCamps.tsx", "Completed"),
        ("Sprint 8 (S8)", "End-to-End System Integration & Validation", "12 October – 25 October 2026", "Rigorous cross-platform testing on mobile Safari, Android Chrome, and Mac browsers, proxy configuration, 5-model benchmark logging.", "Final System Build & Dissertation Report", "Completed"),
    ]

    t_sp = doc.add_table(rows=len(sprint_data) + 1, cols=6)
    t_sp.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_sp, "D3D3D3")

    hdr_sp = t_sp.rows[0]
    set_cell_background(hdr_sp.cells[0], "003366")
    set_cell_background(hdr_sp.cells[1], "003366")
    set_cell_background(hdr_sp.cells[2], "003366")
    set_cell_background(hdr_sp.cells[3], "003366")
    set_cell_background(hdr_sp.cells[4], "003366")
    set_cell_background(hdr_sp.cells[5], "003366")
    hdr_sp.cells[0].width = Inches(0.9)
    hdr_sp.cells[1].width = Inches(1.4)
    hdr_sp.cells[2].width = Inches(1.1)
    hdr_sp.cells[3].width = Inches(1.8)
    hdr_sp.cells[4].width = Inches(1.2)
    hdr_sp.cells[5].width = Inches(0.8)
    for i, title in enumerate(["Sprint", "Phase Name", "Timeline", "Key Technical Activities", "Deliverables", "Status"]):
        p = hdr_sp.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (sp_id, sp_name, sp_time, sp_act, sp_del, sp_stat) in enumerate(sprint_data, start=1):
        row = t_sp.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 50, 50, 60, 60)
        row.cells[0].width = Inches(0.9)
        row.cells[1].width = Inches(1.4)
        row.cells[2].width = Inches(1.1)
        row.cells[3].width = Inches(1.8)
        row.cells[4].width = Inches(1.2)
        row.cells[5].width = Inches(0.8)
        for i, val in enumerate([sp_id, sp_name, sp_time, sp_act, sp_del, sp_stat]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.1)
            r = p.add_run(val)
            if i in [0, 5]:
                r.bold = True
            if i == 5:
                r.font.color.rgb = RGBColor(22, 101, 52)

    add_h2(doc, "5.2 Project Phases")
    add_first_p(
        doc,
        "The eight sprints were logically consolidated into six overarching project phases:"
    )
    add_bullet_point(doc, "Phase 1: Conceptualization & Requirement Engineering", "Establishing clinical guidelines with medical literature, formalizing user personas (Elderly Patient, Family Caregiver), and drafting functional requirements.")
    add_bullet_point(doc, "Phase 2: Core Microservices & Persistence Architecture", "Designing and testing the REST API endpoints, setting up SQLite relational schemas, and implementing transactional CRUD operations.")
    add_bullet_point(doc, "Phase 3: Machine Learning & Vision Engineering", "Curating balanced datasets, programming deep convolutional architectures, optimizing loss functions, and verifying skin chrominance filters.")
    add_bullet_point(doc, "Phase 4: Adaptive Intelligence & Generative Synthesis", "Developing algorithms for response latency modeling, exponential moving average smoothing, and prompt engineering with Gemini 1.5 Flash.")
    add_bullet_point(doc, "Phase 5: Accessible User Experience Engineering", "Building the React 19 single-page mobile client, conducting senior accessibility audits, and integrating Web Speech synthesis and Web Audio.")
    add_bullet_point(doc, "Phase 6: Quality Assurance, Benchmarking & Documentation", "Executing the four-tier testing hierarchy, conducting 5-model comparative benchmarks, verifying field test cases, and authoring technical documentation.")

    add_h2(doc, "5.3 Tasks and Milestones")
    add_first_p(
        doc,
        "Project milestones represent major architectural achievements and verification gates. Table 5.2 outlines the ten critical milestones."
    )

    add_table_caption(doc, "5.2", "Project Milestones and Success Verification Criteria")

    ms_data = [
        ("M1", "Requirements & Clinical Spec Finalized", "19 July 2026", "SRS document, ADA guideline mapping, and relational database schema approved."),
        ("M2", "Backend REST Core Functional", "02 August 2026", "FastAPI server running with automated Swagger UI docs, passing all CRUD tests."),
        ("M3", "DFU Deep Learning Model Retrained", "16 August 2026", "RobustDeepCNN achieving >95% accuracy on independent test split with model checkpointing."),
        ("M4", "Skin Chrominance Segmentation Verified", "30 August 2026", "100% elimination of shadow and room background false-positives on real limb photographs."),
        ("M5", "Adaptive Behavioral Engine Implemented", "13 September 2026", "Latency tracking and EMA schedule shifting correctly identifying repeated delayed doses."),
        ("M6", "Gemini Multimodal Guidance Integrated", "27 September 2026", "Daily guidance endpoint returning formatted JSON with dynamic 7-day care rotations."),
        ("M7", "Doctor Appointment Scheduler Built", "11 October 2026", "Consultation modal booking appointments and triggering audio synthesizer alarms."),
        ("M8", "Google Maps Navigation Integrated", "18 October 2026", "Turn-by-turn navigation URLs launching native Google Maps app with accurate venue coordinates."),
        ("M9", "Comprehensive 5-Model Benchmark Run", "22 October 2026", "Comparative metrics recorded across RobustDeepCNN, ViT, VGG19, ResNet50, MobileNetV2."),
        ("M10", "Final Dissertation & Verification Complete", "25 October 2026", "Complete project report, live demonstration, and code repositories fully finalized."),
    ]

    t_ms = doc.add_table(rows=len(ms_data) + 1, cols=4)
    t_ms.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_ms, "D3D3D3")

    hdr_ms = t_ms.rows[0]
    set_cell_background(hdr_ms.cells[0], "003366")
    set_cell_background(hdr_ms.cells[1], "003366")
    set_cell_background(hdr_ms.cells[2], "003366")
    set_cell_background(hdr_ms.cells[3], "003366")
    hdr_ms.cells[0].width = Inches(0.9)
    hdr_ms.cells[1].width = Inches(2.2)
    hdr_ms.cells[2].width = Inches(1.3)
    hdr_ms.cells[3].width = Inches(2.8)
    for i, title in enumerate(["Milestone", "Milestone Task", "Planned Completion", "Success Verification Criteria"]):
        p = hdr_ms.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (mid, mname, mdate, mcrit) in enumerate(ms_data, start=1):
        row = t_ms.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 70, 70)
        row.cells[0].width = Inches(0.9)
        row.cells[1].width = Inches(2.2)
        row.cells[2].width = Inches(1.3)
        row.cells[3].width = Inches(2.8)
        for i, val in enumerate([mid, mname, mdate, mcrit]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i in [0, 2]:
                r.bold = True

    add_h2(doc, "5.4 Testing Milestones")
    add_first_p(
        doc,
        "Quality assurance was conducted across four structured testing checkpoints:"
    )
    add_bullet_point(doc, "Unit Testing Milestone", "Verifying isolated algorithms: skin chrominance bounding coordinates, granulation crater pixel sums, EMA latency calculations, and Haversine distance computations.")
    add_bullet_point(doc, "API Integration Milestone", "Executing automated FastAPI TestClient suites: verifying HTTP 200 responses, Pydantic schema validation, SQLite foreign key cascades, and reverse proxy routing.")
    add_bullet_point(doc, "AI Model Benchmarking Milestone", "Evaluating 259 independent test samples across 5 distinct model architectures, computing confusion matrices, Precision, Recall, and ROC-AUC curves.")
    add_bullet_point(doc, "End-to-End User Verification Milestone", "Validating complete clinical user journeys simultaneously on physical iPhone Safari and desktop Chrome browsers, testing touch responsiveness and audio alarms.")

    add_h2(doc, "5.5 Risk Register and Mitigation Strategies")
    add_first_p(
        doc,
        "Software deployed in healthcare domains carries inherent technical, ergonomic, and clinical safety risks. Table 5.3 presents the formal "
        "risk register detailing identified failure modes and verified architectural mitigations."
    )

    add_table_caption(doc, "5.3", "Risk Management and Clinical Mitigation Matrix")

    risk_data = [
        ("R1", "High False Positives from Shadows", "Dermal photos with shadows mistakenly classified as necrotic ulcers, inducing severe panic.", "Implemented explicit skin chrominance segmentation and ulcer biomarker thresholds (`crater_pct`, `necr_pct`), achieving 0% false positives on healthy skin crops."),
        ("R2", "Digital Alert Fatigue in Seniors", "Constant alarms causing seniors to mute their devices or abandon the application.", "Engineered adaptive latency tracking with exponential smoothing to shift reminder notifications to align with the patient’s actual meal routines."),
        ("R3", "Generative AI Hallucination", "Gemini LLM recommending unsafe drug dosage modifications or inaccurate clinical guidance.", "Strict prompt bounding constraining Gemini strictly to preventive dietary and foot-care advice, coupled with deterministic expert fallback rules."),
        ("R4", "Google Cloud API Billing Risks", "Third-party map API keys hitting billing limits, crashing camp navigation during viva demos.", "Utilized Google Maps Universal Intent URLs (`https://www.google.com/maps/dir/`), requiring 0 API keys and running 100% free with native app deep-linking."),
        ("R5", "Mobile Network Disconnection", "Slow internet preventing elderly patients from receiving timely dose confirmations.", "Engineered client-side optimistic UI updates, Web Audio synthesis without cloud dependencies, and fast local database caching."),
    ]

    t_risk = doc.add_table(rows=len(risk_data) + 1, cols=4)
    t_risk.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_risk, "D3D3D3")

    hdr_r = t_risk.rows[0]
    set_cell_background(hdr_r.cells[0], "003366")
    set_cell_background(hdr_r.cells[1], "003366")
    set_cell_background(hdr_r.cells[2], "003366")
    set_cell_background(hdr_r.cells[3], "003366")
    hdr_r.cells[0].width = Inches(0.8)
    hdr_r.cells[1].width = Inches(1.8)
    hdr_r.cells[2].width = Inches(2.2)
    hdr_r.cells[3].width = Inches(2.4)
    for i, title in enumerate(["Risk ID", "Identified Technical / Clinical Risk", "Potential Failure Mode", "Implemented Architectural Mitigation"]):
        p = hdr_r.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (rid, rname, rfail, rmit) in enumerate(risk_data, start=1):
        row = t_risk.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 70, 70)
        row.cells[0].width = Inches(0.8)
        row.cells[1].width = Inches(1.8)
        row.cells[2].width = Inches(2.2)
        row.cells[3].width = Inches(2.4)
        for i, val in enumerate([rid, rname, rfail, rmit]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i == 0:
                r.bold = True

print("Chapter 5 module created successfully.")
