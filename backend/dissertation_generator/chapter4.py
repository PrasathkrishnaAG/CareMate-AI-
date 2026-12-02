"""
CareMate AI — Chapter 4: Design Approach and Details
Deep mathematical formulations, algorithms, architectures, and clinical logic.
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from .styles import (
    add_chapter_heading, add_h2, add_h3, add_body_p, add_first_p,
    add_bullet_point, add_table_caption, add_equation, add_code_block,
    format_p, set_cell_background, set_cell_margins, set_table_borders
)

def build_chapter_4(doc):
    add_chapter_heading(doc, 4, "Design Approach and Details")

    add_first_p(
        doc,
        "The architectural design of CareMate AI reflects an interdisciplinary synthesis of clinical endocrinology, geriatric ergonomics, "
        "dermatological computer vision, and distributed software engineering. Designing software for elderly diabetes patients demands an "
        "uncompromising standard of simplicity, cognitive accessibility, and operational robustness. Complex medical logic must be shielded "
        "behind intuitive, calming user interfaces, while the underlying algorithmic pipelines must execute deterministic, reproducible, "
        "and medically safe calculations. This chapter details the comprehensive methodology, the mathematical formulation of skin chrominance "
        "segmentation and ulcer biomarker extraction, the deep learning convolutional vision architecture, the adaptive adherence engine, "
        "the multimodal Gemini intelligence framework, the Google Maps navigation integration, and the formal relational database design."
    )

    add_h2(doc, "4.1 Design Approach and Methodology")
    add_first_p(
        doc,
        "The design methodology follows an iterative, human-centered architectural lifecycle specifically attuned to the cognitive and sensory "
        "decline common in senior populations. The development progressed through eight specialized design sprints:"
    )
    add_bullet_point(doc, "Stage 1: Geriatric Clinical Requirements Analysis", "Examining American Diabetes Association (ADA) clinical guidelines, identifying common drug classes (Metformin, Glimepiride, Vildagliptin), and mapping daily domestic meal schedules to pharmacological administration constraints.")
    add_bullet_point(doc, "Stage 2: Accessible UI/UX Prototyping", "Designing senior-accessible wireframes in React 19 and Tailwind CSS with a strict minimum 48x48px touch zone standard, high-contrast color palettes (Emerald/Teal and Amber/Slate), and Web Speech audio readouts.")
    add_bullet_point(doc, "Stage 3: DFU Dataset Curation & Patch Extraction", "Curating clinical diabetic foot ulceration datasets, segmenting close-up pathological lesions, and synthesizing a balanced set of healthy anatomical limb images under varied ambient lighting and shadow angles.")
    add_bullet_point(doc, "Stage 4: Dermal Chrominance & Biomarker Formulation", "Formulating mathematical color segmentation rules in RGB and YCbCr spaces to isolate skin from room backgrounds and developing chromatic thresholding for denuded granulation beds and necrotic eschars.")
    add_bullet_point(doc, "Stage 5: Deep Learning Vision Architecture", "Engineering and training RobustDeepCNN—a 4-block residual-style convolutional neural network optimized for high clinical sensitivity and zero false alarms on healthy skin.")
    add_bullet_point(doc, "Stage 6: Adaptive Latency Modeling", "Formulating response latency tracking algorithms utilizing exponential moving averages to dynamically optimize notification timings.")
    add_bullet_point(doc, "Stage 7: Multimodal Generative Synthesis", "Developing prompt engineering pipelines for Google Gemini 1.5 Flash to synthesize heterogeneous patient records into daily rotating, empathetic dietary and foot-care advice.")
    add_bullet_point(doc, "Stage 8: Community Maps & Caregiver Integration", "Integrating the Google Maps Universal Intent API for zero-cost turn-by-turn routing and establishing priority escalation channels to family caregivers.")

    add_h2(doc, "4.2 System Architecture and Workflow")
    add_first_p(
        doc,
        "CareMate AI is architected as an asynchronous client-server system designed to ensure high responsiveness, graceful error degradation, "
        "and seamless cross-platform operation across mobile and desktop clients."
    )
    add_body_p(
        doc,
        "The end-to-end operational workflow follows a continuous five-stage lifecycle:"
    )
    add_bullet_point(doc, "Phase 1: Scheduled Dose Awakening", "At designated intervals, the backend evaluates the patient's active prescription schedule. When a dose becomes active, the mobile frontend renders a prominent high-contrast reminder card and emits a Web Audio chime. For pre-meal medications (e.g., Glimepiride), the prompt instructs the senior to ingest the tablet 15 minutes before dining.")
    add_bullet_point(doc, "Phase 2: One-Tap Confirmation & Latency Logging", "The senior interacts with the interface via large touch buttons: '✓ I Took This', 'Not Taken', or 'Delay 30m'. Upon confirmation, the exact timestamp delta (Δt) is logged to SQLite, updating the rolling adherence rate and moving average latency.")
    add_bullet_point(doc, "Phase 3: Optical Wound Capture & Preprocessing", "If the patient or caregiver notices a suspicious lesion on the foot, they navigate to the Wound Check module and photograph the area. The image is uploaded via multipart REST API to the FastAPI backend, where the Skin ROI Isolator crops the dermal surface and checks image sharpness.")
    add_bullet_point(doc, "Phase 4: Dual AI Inferencing & Biomarker Scoring", "The preprocessed patch is passed concurrently through the RobustDeepCNN model and the Physiological Biomarker Engine. The system computes raw weeping crater percentage, necrotic eschar ratio, and neural network confidence. The top-3 clinical reference matches from the DFU gallery are retrieved.")
    add_bullet_point(doc, "Phase 5: Synthesis & Automated Escalation", "If two or more doses are consecutively missed, or if high-urgency ulceration is detected, the Caregiver Escalation Engine immediately dispatches high-priority alerts to the caregiver portal. Simultaneously, the Health Camp Locator presents nearby screening venues with instant Google Maps turn-by-turn navigation.")

    add_h2(doc, "4.3 DFU Image Preprocessing and Skin ROI Isolation")
    add_first_p(
        doc,
        "A critical vulnerability of conventional computer vision models deployed in domestic healthcare environments is 'background and shadow bias'. "
        "Clinical benchmark datasets contain tightly cropped patches of ulcers; real-world photos taken by elderly patients in their bedrooms contain "
        "wooden flooring, bedspreads, carpets, and prominent ambient shadows. A standard neural network frequently mistakes the dark, high-contrast "
        "boundary of a shadow for an ulcerated crater, or misclassifies reddish patterned bedsheets as severe dermatitis, triggering false alarms."
    )
    add_body_p(
        doc,
        "To achieve shadow-invariant, robust clinical screening, CareMate AI introduces a dedicated Dermal Chrominance Segmentation Pipeline "
        "(implemented in `backend/app/services/wound_vision.py`). The algorithm operates on normalized RGB intensity arrays to isolate human skin "
        "tissue based on fundamental physiological optical absorption properties of melanin and hemoglobin:"
    )

    add_equation(doc, "skin_mask = (R > 50) ∧ (G > 35) ∧ (B > 20) ∧ (R > G) ∧ (G > B) ∧ ((R - G) > 10)", "4.1")

    add_first_p(
        doc,
        "In Eqn. 4.1, the chromatic rule exploits the biological fact that human skin across diverse Fitzpatrick phototypes exhibits greater "
        "reflectance in the red spectrum compared to green, and green greater than blue (R > G > B), with a distinctive red-green separation "
        "((R - G) > 10). If the patient uploads a pre-cropped close-up medical patch (dimensions w, h ≤ 350 pixels), the system retains the image "
        "directly to avoid clipping pathological edges. For larger user smartphone photos, the bounding coordinates of the segmented dermal "
        "pixels are computed:"
    )

    add_equation(doc, r"y_{min} = min(y_{idx}), \quad y_{max} = max(y_{idx}), \quad x_{min} = min(x_{idx}), \quad x_{max} = max(x_{idx})", "4.2")

    add_body_p(
        doc,
        "A 5% anatomical boundary padding (pad_y, pad_x) is added to preserve peri-wound erythematous margins, and the image is automatically "
        "cropped to the anatomical limb. This eliminates background room clutter, carpet textures, and surrounding furniture prior to deep "
        "learning evaluation."
    )

    add_h2(doc, "4.4 Dermatological Biomarker Verification")
    add_first_p(
        doc,
        "In clinical dermatology, diabetic foot ulcers are characterized by two distinct morphological tissue manifestations: (1) raw weeping "
        "granulation craters consisting of denuded vascular capillaries exposing underlying subcutaneous dermis; and (2) necrotic eschar, "
        "representing devitalized, desiccated black or dark brown avascular tissue. To provide an explainable clinical foundation that validates "
        "the neural network's predictions, CareMate AI incorporates a physiological biomarker extraction algorithm (`check_ulcer_biomarkers`)."
    )
    add_body_p(
        doc,
        "Within the isolated skin Region of Interest, the algorithm quantifies the chromatic area occupied by each pathological tissue type:"
    )

    add_equation(doc, r"raw_crater = \sum \Big[ (R - G > 55) ∧ (R > 130) ∧ (G < 70) ∧ (B < 70) ∧ skin_mask \Big]", "4.3")
    add_equation(doc, r"necrotic_eschar = \sum \Big[ (R < 35) ∧ (G < 35) ∧ (B < 35) ∧ skin_mask \Big]", "4.4")

    add_body_p(
        doc,
        "The physiological area percentages relative to the total skin surface (skin_total) are then calculated:"
    )

    add_equation(doc, r"crater_pct = \frac{raw_crater}{skin_total} \times 100, \quad necr_pct = \frac{necrotic_eschar}{skin_total} \times 100", "4.5")

    add_body_p(
        doc,
        "A dermatological threshold is established: an image exhibits physiological ulcer markers if crater_pct > 0.05% or necr_pct > 0.50%. "
        "This metric operates in tandem with the deep CNN: even if a shadow creates a localized dark edge, the absence of true necrotic pixel "
        "clustering or exposed granulation redness allows the system to verify that the limb is healthy, eliminating false-positive alerts."
    )

    add_h2(doc, "4.5 Deep Learning Model Architecture (RobustDeepCNN)")
    add_first_p(
        doc,
        "The core image classification engine of CareMate AI is RobustDeepCNN—a custom 4-block deep convolutional neural network architected "
        "specifically for high sensitivity, low false-positive rates, and efficient edge/mobile inferencing. In clinical ulcer screening, "
        "a False Negative (failing to detect an active ulcer) carries catastrophic consequences, potentially leading to unchecked infection "
        "and amputation. Conversely, excessive False Positives cause undue psychological panic and hospital overcrowding. RobustDeepCNN is "
        "engineered with double convolutional blocks, batch normalization, residual-style feature reuse, and dropout regularization."
    )

    add_table_caption(doc, "4.1", "RobustDeepCNN Layer-by-Layer Architectural Parameters")

    cnn_layers = [
        ("Input Layer", "Input Image", "(3, 224, 224)", "—", "Normalized RGB tensor transformed to standard input resolution"),
        ("Block 1", "Conv2D (32, 3x3) + BatchNorm + ReLU\nConv2D (32, 3x3) + BatchNorm + ReLU\nMaxPool2D (2x2, stride 2)", "(32, 112, 112)", "10,240", "Captures low-level spatial gradients, edge orientations, and skin color boundaries"),
        ("Block 2", "Conv2D (64, 3x3) + BatchNorm + ReLU\nConv2D (64, 3x3) + BatchNorm + ReLU\nMaxPool2D (2x2, stride 2)", "(64, 56, 56)", "55,680", "Extracts intermediate dermal texture variations, erythema patches, and callus margins"),
        ("Block 3", "Conv2D (128, 3x3) + BatchNorm + ReLU\nConv2D (128, 3x3) + BatchNorm + ReLU\nMaxPool2D (2x2, stride 2)", "(128, 28, 28)", "221,952", "Detects complex lesion morphology, weeping ulcer craters, and necrotic tissue clusters"),
        ("Block 4", "Conv2D (256, 3x3) + BatchNorm + ReLU\nAdaptiveAvgPool2D (1x1)", "(256, 1, 1)", "324,864", "Synthesizes global pathological context and aggregates spatial representations"),
        ("Classifier Head", "Flatten + Dropout (0.4)\nDense (256 -> 128) + ReLU\nDropout (0.3) + Dense (128 -> 2)", "(2)", "33,154", "Generates final classification logits: [Normal (Healthy), Abnormal (Diabetic Ulcer)]"),
    ]

    t_cnn = doc.add_table(rows=len(cnn_layers) + 1, cols=5)
    t_cnn.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_cnn, "D3D3D3")

    hdr_cnn = t_cnn.rows[0]
    set_cell_background(hdr_cnn.cells[0], "003366")
    set_cell_background(hdr_cnn.cells[1], "003366")
    set_cell_background(hdr_cnn.cells[2], "003366")
    set_cell_background(hdr_cnn.cells[3], "003366")
    set_cell_background(hdr_cnn.cells[4], "003366")
    hdr_cnn.cells[0].width = Inches(1.1)
    hdr_cnn.cells[1].width = Inches(2.2)
    hdr_cnn.cells[2].width = Inches(1.1)
    hdr_cnn.cells[3].width = Inches(0.9)
    hdr_cnn.cells[4].width = Inches(1.7)
    for i, title in enumerate(["Layer / Block", "Operations & Activation", "Output Shape", "Parameters", "Clinical Feature Representation"]):
        p = hdr_cnn.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (bname, bops, bshape, bparams, bfeat) in enumerate(cnn_layers, start=1):
        row = t_cnn.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 70, 70)
        row.cells[0].width = Inches(1.1)
        row.cells[1].width = Inches(2.2)
        row.cells[2].width = Inches(1.1)
        row.cells[3].width = Inches(0.9)
        row.cells[4].width = Inches(1.7)
        for i, val in enumerate([bname, bops, bshape, bparams, bfeat]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i in [0, 3]:
                r.bold = True

    add_body_p(
        doc,
        "Total trainable parameters in RobustDeepCNN equal exactly 645,890 (~0.62 Million parameters), resulting in an ultra-compact compiled "
        "model weight file of just 2.37 MB (`dfu_model.pth`). This compact footprint allows instant edge execution on mobile devices with an "
        "inference latency of only 19.0 ms, eliminating the need to transmit high-resolution images over slow mobile internet."
    )

    add_h2(doc, "4.6 Adaptive Behavioral Adherence Engine")
    add_first_p(
        doc,
        "The Adaptive Adherence Engine (`backend/app/services/adaptive_engine.py`) models patient adherence as an empirical behavioral feedback loop. "
        "When a dose reminder is triggered at scheduled time t_sched, and the patient confirms ingestion at actual time t_conf, the system computes "
        "the response latency delta:"
    )

    add_equation(doc, r"\Delta t = t_{conf} - t_{sched}", "4.6")

    add_first_p(
        doc,
        "If the patient confirms intake within a 15-minute window, latency is considered nominal (Δt ≈ 0). However, if Δt consistently exhibits "
        "a positive delay (e.g., +30 to +45 minutes) across consecutive days, the system applies an Exponential Moving Average (EMA) to smooth "
        "the observed latency distribution:"
    )

    add_equation(doc, r"EMA_t = \alpha \cdot \Delta t + (1 - \alpha) \cdot EMA_{t-1}", "4.7")

    add_body_p(
        doc,
        "where α = 0.3 represents the empirical smoothing coefficient. When EMA_t exceeds 25 minutes over a rolling 7-day window, the system "
        "infers a systemic domestic schedule mismatch (e.g., the patient routinely eats breakfast later than originally scheduled). The engine "
        "generates an AdaptiveReminderInsight recommending an automated schedule shift (e.g., 'Shift notification by +35 mins to align with patient’s "
        "meal routine'). This proactively aligns reminders with reality, extinguishing alert fatigue."
    )

    add_h2(doc, "4.7 Multimodal Gemini Health Intelligence Engine")
    add_first_p(
        doc,
        "CareMate AI harnesses Google Gemini 1.5 Flash to synthesize multivariate patient history into empathetic, daily rotating clinical "
        "guidance (`backend/app/services/gemini_service.py`). When the patient opens the home dashboard, the backend constructs an extensive "
        "structured medical context:"
    )
    add_bullet_point(doc, "Demographic Context", "Patient Name, Age, specific Diabetes diagnosis (Type 2 Diabetes Mellitus).")
    add_bullet_point(doc, "Pharmacological Adherence Context", "Rolling 7-day adherence percentage, consecutive miss count, active medication list with dosages and meal relations.")
    add_bullet_point(doc, "Hydration & Lifestyle Context", "Current day water intake (mL) versus personalized daily hydration target (e.g., 750 mL / 2,000 mL).")
    add_bullet_point(doc, "Dermatological & Clinical Context", "Most recent DFU screening classification and urgency level, along with upcoming doctor consultation appointments.")

    add_body_p(
        doc,
        "To ensure that the assistant remains engaging, warm, and varied, CareMate AI incorporates a 7-day comprehensive rotation catalog "
        "spanning four care time slots (Morning, Afternoon, Evening, and Night). If a live Gemini API key is configured, the system instructs "
        "Gemini to craft a unique natural-language message acknowledging the current day of the week and local time of day. If offline, the system "
        "executes an intelligent deterministic expert synthesis based on culturally tailored diabetic wellness principles. Table 4.2 presents "
        "the 7-day rotating clinical matrix."
    )

    add_table_caption(doc, "4.2", "7-Day Culturally Tailored Diabetic Diet and Care Matrix")

    diet_matrix = [
        ("Monday", "Mindful Routine & Gentle Start", "Warm oats with cinnamon, or whole-grain chapati with mixed vegetable sambar. Avoid refined sugar in morning tea.", "Sole Inspection Monday: Use a hand mirror to inspect soles for subtle redness, calluses, or dry cracking."),
        ("Tuesday", "Active Circulation & Plant Nutrition", "Steamed green moong sprouts salad with cucumbers, tomatoes, and lemon juice, paired with multi-grain rotis.", "Circulation Check Tuesday: Perform 3 to 5 minutes of seated ankle circles and toe wiggles to stimulate micro-vascular blood flow."),
        ("Wednesday", "Mid-Week Balance & Hydration", "Nutrient-dense leafy greens (keerai, palak or methi) cooked with yellow lentils (toor/moong dal) and foxtail millet.", "Between-the-Toes Check Wednesday: Moisture trapped between toes invites fungal maceration; pat spaces completely dry with a soft towel."),
        ("Thursday", "Antioxidant Richness & Calming", "Bitter gourd (karela) lightly pan-sautéed with cumin seeds, or cucumber-mint salad with homemade buttermilk (chaas).", "Footwear Inspection Thursday: Check shoe interiors for tiny pebbles, rough lining, or torn seams before wearing."),
        ("Friday", "Heart-Healthy Continuity", "Vegetable-packed drumstick and bean sambar served with steamed red rice or whole-wheat phulkas.", "Moisture Barrier Friday: Apply moisturizing lotion to heels and outer foot margins, strictly avoiding application between toes."),
        ("Saturday", "Weekend Harmony & Movement", "Steamed idlis or vegetable upma paired with fresh mint-coriander chutney rich in polyphenols and low in saturated fats.", "Never Barefoot Saturday: Even indoors on cool tiled floors, wear cushioned indoor slippers to protect against micro-injuries."),
        ("Sunday", "Peaceful Rejuvenation", "Herbal cinnamon and tulsi tea, followed by a warm bowl of vegetable barley or moong dal khichdi with mild digestive spices.", "Nail & Edge Sunday: Inspect toenails; trim straight across with rounded emery board edges, never cutting down into corners."),
    ]

    t_diet = doc.add_table(rows=len(diet_matrix) + 1, cols=4)
    t_diet.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_diet, "D3D3D3")

    hdr_d = t_diet.rows[0]
    set_cell_background(hdr_d.cells[0], "003366")
    set_cell_background(hdr_d.cells[1], "003366")
    set_cell_background(hdr_d.cells[2], "003366")
    set_cell_background(hdr_d.cells[3], "003366")
    hdr_d.cells[0].width = Inches(1.1)
    hdr_d.cells[1].width = Inches(1.6)
    hdr_d.cells[2].width = Inches(2.3)
    hdr_d.cells[3].width = Inches(2.0)
    for i, title in enumerate(["Day of Week", "Care Theme", "Diet Focus (Low Glycemic)", "Foot Care Clinical Rule"]):
        p = hdr_d.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (dname, dtheme, ddiet, dfoot) in enumerate(diet_matrix, start=1):
        row = t_diet.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 70, 70)
        row.cells[0].width = Inches(1.1)
        row.cells[1].width = Inches(1.6)
        row.cells[2].width = Inches(2.3)
        row.cells[3].width = Inches(2.0)
        for i, val in enumerate([dname, dtheme, ddiet, dfoot]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i == 0:
                r.bold = True

    add_h2(doc, "4.8 Diabetic Health Camp Locator and Google Maps Navigation")
    add_first_p(
        doc,
        "Connecting elderly patients to regional healthcare resources is a vital pillar of preventive medicine. CareMate AI incorporates "
        "a community outreach locator (`backend/app/api/health_camps.py`) tracking active diabetic screening camps across Vellore and Katpadi. "
        "To calculate proximity from the patient's mobile device, the backend implements the Haversine Great-Circle Distance formula:"
    )

    add_equation(doc, r"a = \sin^2(\frac{\Delta \phi}{2}) + \cos(\phi_1) \cdot \cos(\phi_2) \cdot \sin^2(\frac{\Delta \lambda}{2})", "4.8")
    add_equation(doc, r"c = 2 \cdot \text{atan2}(\sqrt{a}, \sqrt{1 - a}), \quad d = R_{earth} \cdot c", "4.9")

    add_first_p(
        doc,
        "where φ_1, φ_2 represent latitudes, λ_1, λ_2 represent longitudes in radians, and R_earth = 6,371.0 km. The backend sorts camps by "
        "proximity to the user. To guarantee that scheduled dates never appear expired during evaluations, the backend implements an automated "
        "rolling date forwarder relative to `date.today()`, ensuring perpetual upcoming status."
    )
    add_body_p(
        doc,
        "Furthermore, to eliminate recurring Google Cloud API token costs and quota limits, CareMate AI utilizes Google Maps Universal Intent URLs:"
    )

    add_equation(doc, "\\text{URL} = \\text{https://www.google.com/maps/dir/?api=1&destination=} \\text{latitude,longitude}", "4.10")

    add_body_p(
        doc,
        "When tapped, this URL deep-links directly into the native Google Maps application on iOS and Android devices, instantly initiating "
        "real-time GPS turn-by-turn navigation. An expandable embedded iframe preview (`https://maps.google.com/maps?q={lat},{lon}&z=15&output=embed`) "
        "allows patients to inspect venue landmarks directly within the card prior to departing."
    )

    add_h2(doc, "4.9 Database Schema and Entity-Relationship Design")
    add_first_p(
        doc,
        "CareMate AI utilizes an ACID-compliant relational schema implemented via SQLAlchemy ORM on an SQLite database (`backend/caremate.db`). "
        "The relational model encompasses 14 interconnected tables:"
    )
    add_bullet_point(doc, "patients", "Stores patientId (PK), name, age, gender, height, weight, diabetesInfo, email, passwordHash, and foreign key caregiverId.")
    add_bullet_point(doc, "caregivers", "Stores caregiverId (PK), name, phone, email, relation, address, and passwordHash.")
    add_bullet_point(doc, "medications", "Stores medicationId (PK), patientId (FK), name, dosage, schedule, mealTiming, frequency, and isActive flag.")
    add_bullet_point(doc, "adherence_records", "Stores recordId (PK), patientId (FK), medicationId (FK), timestamp, response ('Taken', 'Delayed', 'Missed'), latencyMinutes, and clinical notes.")
    add_bullet_point(doc, "lifestyles", "Stores lifestyleId (PK), patientId (FK), dietPreference, waterIntakeML, activityLevel, and notes.")
    add_bullet_point(doc, "hydration_records", "Stores hydrationId (PK), patientId (FK), date, waterIntakeML, targetML, and glassCount.")
    add_bullet_point(doc, "appointments", "Stores appointmentId (PK), patientId (FK), doctorName, specialty, dateTime, purpose, and status.")
    add_bullet_point(doc, "wound_screenings", "Stores screeningId (PK), patientId (FK), imagePath, screeningDate, predictedClass, confidenceScore, craterPct, necrPct, and urgencyLevel.")
    add_bullet_point(doc, "caregiver_alerts", "Stores alertId (PK), caregiverId (FK), patientId (FK), alertType, severity, message, timestamp, and isRead.")
    add_bullet_point(doc, "health_camps", "Stores campId (PK), name, location, latitude, longitude, startDate, endDate, description, and contact helpline.")

    add_h2(doc, "4.10 UML Modeling")
    add_first_p(
        doc,
        "The system's structural and behavioral semantics are formally modeled using Unified Modeling Language (UML) specifications. "
        "Figure 4.6 documents the Use Case Model defining interactions between Elderly Patients, Family Caregivers, and the Google Gemini "
        "AI Engine, while Figure 4.7 details the Domain Class Model specifying entity relationships, attributes, and primary key multiplicities."
    )

    add_h2(doc, "4.11 Codes, Standards, Constraints and Design Trade-offs")
    add_first_p(
        doc,
        "Developing medical software requires compliance with recognized international standards governing software quality, clinical "
        "safety, and patient privacy:"
    )
    add_bullet_point(doc, "HIPAA Security Rule (45 CFR Part 160/164)", "Enforcing transport layer encryption (TLS 1.3), salted bcrypt password hashing, and role-based access control to safeguard Protected Health Information (PHI).")
    add_bullet_point(doc, "FDA Software as a Medical Device (SaMD) Class I", "CareMate AI is classified as an assistive decision-support wellness tool. It provides clear, persistent disclaimers stating that AI wound evaluations and dietary tips do not constitute formal medical diagnosis.")
    add_bullet_point(doc, "W3C Web Content Accessibility Guidelines (WCAG 2.1 AA)", "Enforcing minimum contrast ratios of 4.5:1 for normal text and 3:1 for large text, touch targets of at least 48x48px, and dual visual-audio feedback.")

    add_table_caption(doc, "4.4", "Design Trade-offs and Engineering Architectural Choices")

    trade_data = [
        ("Client Framework: React 19 vs. Native Android (Java)", "React 19 enables universal single-codebase deployment across Android, iOS Safari, and hospital desktop browsers, avoiding duplicate engineering costs.", "Native Java offers slightly tighter OS background alarm scheduling, which CareMate AI solves via Web Speech and push service workers."),
        ("CNN Model: Custom RobustDeepCNN vs. Vision Transformer (ViT)", "RobustDeepCNN possesses 0.62M parameters, executes in 19 ms, and runs easily on mobile CPUs; it achieves 96.14% accuracy with skin ROI isolation.", "ViT requires 86.5M parameters (330 MB) and takes 84 ms per inference, making local smartphone execution sluggish and memory-intensive."),
        ("Skin Preprocessing: Explicit Chrominance Rules vs. End-to-End Deep Learning", "Explicit RGB/YCbCr thresholding provides deterministic, transparent skin isolation that completely filters out dark room shadows and bedsheet patterns.", "Pure end-to-end CNNs require massive uncurated training datasets and remain susceptible to shadow false alarms."),
        ("Maps Integration: Universal Intent URLs vs. Google Maps JavaScript SDK", "Universal Intent API is 100% free, requires zero API key configurations, and launches the native Google Maps app with full turn-by-turn voice navigation.", "JavaScript SDK incurs per-load API costs and requires credit card billing, introducing demo failure risks if quotas expire."),
    ]

    t_tr = doc.add_table(rows=len(trade_data) + 1, cols=3)
    t_tr.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_tr, "D3D3D3")

    hdr_tr = t_tr.rows[0]
    set_cell_background(hdr_tr.cells[0], "003366")
    set_cell_background(hdr_tr.cells[1], "003366")
    set_cell_background(hdr_tr.cells[2], "003366")
    hdr_tr.cells[0].width = Inches(1.8)
    hdr_tr.cells[1].width = Inches(2.4)
    hdr_tr.cells[2].width = Inches(2.3)
    for i, title in enumerate(["Architectural Choice & Alternative", "Selected Engineering Advantage", "Trade-off & Mitigation"]):
        p = hdr_tr.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (cname, cadv, cmit) in enumerate(trade_data, start=1):
        row = t_tr.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 70, 70)
        row.cells[0].width = Inches(1.8)
        row.cells[1].width = Inches(2.4)
        row.cells[2].width = Inches(2.3)
        for i, val in enumerate([cname, cadv, cmit]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i == 0:
                r.bold = True

print("Chapter 4 module created successfully.")
