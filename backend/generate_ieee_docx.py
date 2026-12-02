import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DOCX = PROJECT_ROOT / "CareMate_AI_IEEE_Manuscript.docx"
DOCS_DIR = PROJECT_ROOT / "docs"

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_background(cell, hex_color):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_table_borders(table, color="D3D3D3"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="8" w:space="0" w:color="{color}"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>
            <w:insideV w:val="none"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def build_manuscript():
    doc = Document()

    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)

    # Styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(8)
    run_title = p_title.add_run("CareMate AI: An Adaptive Medication Adherence and Preventive Care Assistant for Elderly Diabetes Patients")
    run_title.font.size = Pt(18)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    # Author Block Table (2 Columns)
    tbl_authors = doc.add_table(rows=1, cols=2)
    tbl_authors.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_authors.autofit = False

    for col in tbl_authors.columns:
        col.width = Inches(3.2)

    # Author 1
    c1 = tbl_authors.cell(0, 0)
    set_cell_margins(c1, top=60, bottom=60, left=80, right=80)
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.line_spacing = 1.15
    r = p1.add_run("Prasath Krishna A G\n")
    r.bold = True
    r.font.size = Pt(10.5)
    r_aff = p1.add_run("School of Computer Science Engineering and Information Systems\nVellore Institute of Technology, Vellore, India\n")
    r_aff.font.size = Pt(8.5)
    r_aff.font.italic = True
    r_email = p1.add_run("prasathkrishna.ag2022@vitstudent.ac.in")
    r_email.font.size = Pt(8.5)
    r_email.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    # Author 2
    c2 = tbl_authors.cell(0, 1)
    set_cell_margins(c2, top=60, bottom=60, left=80, right=80)
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.line_spacing = 1.15
    r2 = p2.add_run("Dr. Mohanraj G\n")
    r2.bold = True
    r2.font.size = Pt(10.5)
    r2_aff = p2.add_run("School of Computer Science Engineering and Information Systems\nVellore Institute of Technology, Vellore, India\n")
    r2_aff.font.size = Pt(8.5)
    r2_aff.font.italic = True
    r2_email = p2.add_run("mohanraj.gopal@vit.ac.in")
    r2_email.font.size = Pt(8.5)
    r2_email.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    # Abstract Box
    p_abs = doc.add_paragraph()
    p_abs.paragraph_format.space_before = Pt(14)
    p_abs.paragraph_format.space_after = Pt(6)
    p_abs.paragraph_format.line_spacing = 1.15
    r_abs_title = p_abs.add_run("Abstract—")
    r_abs_title.bold = True
    r_abs_title.font.size = Pt(9.5)
    
    abs_text = (
        "Older adults with Type 2 Diabetes Mellitus face daily self-management challenges spanning complex polypharmacy "
        "regimens, fluid balance, periodic clinical visits, and the silent threat of Diabetic Foot Ulcers (DFUs). Conventional "
        "mobile health solutions rely on rigid fixed-time reminder alarms that fail to adapt to personal daily routines, "
        "inducing alarm fatigue, and lack integrated, edge-executable computer vision for early foot complication screening. "
        "This paper presents CareMate AI, a mobile-first preventive healthcare assistant combining adaptive medication "
        "scheduling, caregiver escalation, hydration tracking, clinical appointment management, local health-camp navigation, "
        "and deep-learning-based DFU screening. The image-screening pipeline integrates an RGB skin-region chrominance "
        "segmentation filter, chromatic biomarker extraction (measuring weeping granulation craters and necrotic eschar), "
        "and a custom four-block residual convolutional neural network (RobustDeepCNN). On a stratified benchmark test split "
        "(N = 259 patches extracted from 493 original clinical images), CareMate AI achieves 96.14% classification accuracy, "
        "93.40% precision, 97.06% sensitivity, 95.54% specificity, a 95.19% F1-score, and an ROC-AUC of 0.982, operating "
        "with an inference latency of 19.0 ms (0.62M parameters, 2.37 MB disk footprint). An ablation comparison demonstrates "
        "that coupling skin-region isolation and chromatic biomarkers with the CNN improves classification precision by +9.05 "
        "percentage points and reduces false-positive alarms from 18 down to 7 compared to unsegmented inference. CareMate AI "
        "is engineered as an assistive self-management and pre-clinical triage tool and does not provide autonomous clinical diagnosis."
    )
    r_abs = p_abs.add_run(abs_text)
    r_abs.font.size = Pt(9)

    # Keywords
    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_before = Pt(2)
    p_kw.paragraph_format.space_after = Pt(14)
    r_kw_title = p_kw.add_run("Keywords—")
    r_kw_title.bold = True
    r_kw_title.font.italic = True
    r_kw_title.font.size = Pt(9)
    r_kw = p_kw.add_run("diabetes self-management, medication adherence, adaptive reminders, diabetic foot ulcer, skin segmentation, convolutional neural network, caregiver support, mobile health.")
    r_kw.font.italic = True
    r_kw.font.size = Pt(9)

    # Divider line
    p_div = doc.add_paragraph()
    p_div.paragraph_format.space_after = Pt(10)
    p_div_run = p_div.add_run("―" * 58)
    p_div_run.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER

    def add_section_header(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    def add_subsection_header(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(title)
        run.font.italic = True
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    def add_body_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
        return p

    def add_figure(img_path, caption, width=Inches(6.2)):
        if img_path.exists():
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(10)
            p_img.paragraph_format.space_after = Pt(4)
            p_img.add_run().add_picture(str(img_path), width=width)
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(12)
            run_cap = p_cap.add_run(caption)
            run_cap.font.size = Pt(8.5)
            run_cap.font.italic = True
            run_cap.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # SECTION I
    add_section_header("I. INTRODUCTION")
    add_body_p(
        "Type 2 Diabetes Mellitus represents a debilitating chronic metabolic disorder requiring continuous self-management "
        "to prevent severe microvascular and macrovascular complications. Older diabetic patients frequently navigate "
        "complex polypharmacy regimens (multiple daily oral hypoglycemics, statins, and subcutaneous insulin injections), "
        "maintain strict hydration targets, and monitor foot skin integrity. In geriatric cohorts, age-related cognitive decline, "
        "arthritis, and diabetic peripheral neuropathy compound these challenges. Neuropathy numbs plantar sensation, "
        "allowing minor abrasions and calluses to silently progress into ulcerated lesions, osteomyelitis, and systemic sepsis. "
        "Clinical data indicate that more than 85% of lower-limb amputations are preceded by preventable diabetic foot ulcers (DFUs)."
    )
    add_body_p(
        "Existing mobile health reminder applications present two primary engineering limitations: "
        "(1) Rigid Notification Scheduling: Fixed-time alarms do not account for behavioral variability in meal or wake times, "
        "causing patients to dismiss or ignore notifications ('alarm fatigue'). (2) Fragile Mobile Vision Screening: Direct "
        "application of deep convolutional neural networks to unconstrained home-captured smartphone photos suffers from "
        "high false-positive rates caused by room furniture, floor shadows, and varying skin tones."
    )
    add_body_p(
        "CareMate AI addresses these dual challenges through a unified mobile-first software architecture. It incorporates "
        "an Exponential Moving Average (EMA) behavioral reminder engine that dynamically shifts notification times within "
        "clinician-approved bounds, paired with an automated caregiver escalation pathway. Concurrently, it implements a "
        "two-stage dermal vision pipeline that couples color-space skin-region isolation and physiological chromatic biomarkers "
        "with a custom 4-block residual CNN (RobustDeepCNN). This paper details the system architecture, mathematical formulations, "
        "empirical evaluations, and ablation findings of the CareMate AI framework."
    )

    # SECTION II
    add_section_header("II. RELATED WORK")
    add_body_p(
        "Mobile interventions can improve medication compliance in chronic disease management, although longitudinal efficacy "
        "varies across demographic cohorts [1]–[5]. Systematic reviews focused on Type 2 diabetes demonstrate that digital "
        "self-management apps support glycemic control and treatment compliance [1], [3], [5]. In older adults, interventions "
        "that coordinate communication between seniors, family caregivers, and clinical providers yield superior outcomes "
        "compared to isolated patient tools [6]–[8]. The World Health Organization identifies therapeutic adherence as a "
        "multidimensional construct requiring social and behavioral alignment [9]."
    )
    add_body_p(
        "In computer vision for diabetic foot complications, convolutional neural networks (CNNs), vision transformers, "
        "and hybrid transfer-learning architectures have achieved high accuracy on curated image benchmarks [10]–[12]. "
        "However, models trained exclusively on tightly cropped clinical patches degrade when deployed on smartphone photographs "
        "containing complex domestic backgrounds, varying illumination, and diverse patient phototypes. CareMate AI resolves "
        "this gap through pre-classification chrominance segmentation, color constancy normalization, and chromatic biomarker fusion."
    )

    # SECTION III
    add_section_header("III. SYSTEM ARCHITECTURE AND IMPLEMENTATION")
    add_body_p(
        "CareMate AI utilizes a client-server microservice architecture optimized for mobile devices (Fig. 1). The frontend "
        "is built with React 19, TypeScript, and Tailwind CSS, providing a responsive single-page application tailored for "
        "older adults (large touch targets >= 48 px, high contrast, clean typography). The backend is powered by Python FastAPI, "
        "using SQLAlchemy ORM and an SQLite relational database. Vision processing and neural network inference are executed "
        "using OpenCV, NumPy, and PyTorch. Daily health guidance is generated using Google Gemini 1.5 Flash via REST endpoints, "
        "with a deterministic 7-day clinical fallback rulebook. External clinic navigation utilizes Haversine distance "
        "calculations linked to universal Google Maps URLs."
    )

    # Insert Fig 1
    add_figure(DOCS_DIR / "fig1_system_architecture.png", "Fig. 1. CareMate AI client-server and AI-service architecture.")

    # Table I
    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t1 = p_t1.add_run("TABLE I. IMPLEMENTATION TECHNOLOGY STACK")
    r_t1.bold = True
    r_t1.font.size = Pt(9)

    t1_data = [
        ("Layer / Tier", "Technology", "Functional Role in CareMate AI"),
        ("Frontend", "React 19, TypeScript, Tailwind CSS", "Responsive, accessible senior & caregiver interface"),
        ("Backend", "Python FastAPI, Pydantic", "Asynchronous REST services & validation logic"),
        ("Persistence", "SQLite, SQLAlchemy ORM", "Patient profiles, adherence logs, screening records"),
        ("Vision AI", "PyTorch, OpenCV, NumPy", "Skin chrominance isolation, biomarkers & RobustDeepCNN"),
        ("Guidance", "Google Gemini 1.5 Flash", "Contextual daily preventive geriatric advice"),
        ("Navigation", "Haversine Formula, Google Maps URLs", "Health camp proximity and turn-by-turn routing")
    ]
    t1 = doc.add_table(rows=len(t1_data), cols=3)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1)
    for r_idx, row in enumerate(t1_data):
        for c_idx, val in enumerate(row):
            cell = t1.cell(r_idx, c_idx)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.size = Pt(8.5)
            if r_idx == 0:
                run.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                set_cell_background(cell, "1E3A8A")
            else:
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F8FAFC")

    # SECTION IV
    add_section_header("IV. METHODOLOGY")
    add_subsection_header("A. Adaptive Medication Reminders and Safety Escalation")
    add_body_p(
        "The adaptive reminder engine records the delay Δt between the scheduled dose time T_sched and the patient's actual "
        "confirmation time T_conf: Δt = T_conf - T_sched. To capture habit shifts without over-reacting to one-off delays, "
        "an Exponential Moving Average (EMA) with smoothing factor α = 0.35 updates the expected latency: "
        "EMA_t = α·Δt + (1 - α)·EMA_{t-1}. When EMA_t >= 20 minutes over consecutive doses, the engine suggests a bounded "
        "schedule shift: T_remind = T_sched + min(EMA_t, 45 mins)."
    )
    add_body_p(
        "Clinical Safety Invariant: Reminder adjustments only alter the notification alarm time. Prescribed drug entities, "
        "dose amounts, frequencies, and clinician-specified regimens are strictly immutable. If a patient accumulates "
        ">= 2 consecutive unconfirmed doses, the Caregiver Escalation Engine immediately dispatches a priority notification "
        "to the linked caregiver portal."
    )

    # Insert Fig 2
    add_figure(DOCS_DIR / "fig2_reminder_workflow.png", "Fig. 2. Behaviour-informed reminder adjustment workflow.")

    add_subsection_header("B. Dermal Chrominance Isolation and Chromatic Biomarkers")
    add_body_p(
        "Home photographs often contain blankets, rugs, and ambient shadows. CareMate AI applies an RGB chrominance segmentation mask: "
        "M_skin(x, y) = 1 if (R > 50 and G > 35 and B > 20 and R > G and G > B and (R - G) > 10), else 0. "
        "For uncropped mobile photographs (w, h > 350 px), the largest connected component in M_skin is extracted, expanded "
        "with a 5% margin, and cropped. Pre-cropped close-up patches (w, h <= 350 px) bypass bounding-box expansion."
    )
    add_body_p(
        "Within the isolated dermal region, two chromatic biomarker ratios are computed relative to the total skin pixel count N_skin: "
        "(1) Granulation / Weeping Crater Ratio (B_crater): Measures hyper-erythemic ulceration where R > 130, G < 80, B < 80, "
        "and R/(G + B + 1) > 1.25. (2) Necrotic Eschar Ratio (B_eschar): Quantifies non-viable dark necrotic tissue where R < 45, "
        "G < 45, and B < 45."
    )

    add_subsection_header("C. RobustDeepCNN Architecture and Screening Synthesis")
    add_body_p(
        "The cropped dermal patch is scaled to 224x224 and normalized using ImageNet parameters (mean=[0.485, 0.456, 0.406], "
        "std=[0.229, 0.224, 0.225]). It is fed into RobustDeepCNN, a custom 4-block convolutional network with residual connections: "
        "Block 1 (3->32 filters, 3x3), Block 2 (32->64 filters), Block 3 (64->128 filters), Block 4 (128->256 filters with "
        "adaptive average pooling), and a 2-layer dense classifier with dropout (0.4 and 0.3). The final composite Ulcer Score combines "
        "the neural output with the chromatic biomarkers: S_ulcer = 0.70·P_CNN(Abnormal) + 0.15·B_crater + 0.15·B_eschar. "
        "If S_ulcer >= 0.50, the screening output is flagged as Abnormal (Diabetic Ulcer) with priority triage."
    )

    # Insert Fig 3
    add_figure(DOCS_DIR / "fig3_wound_screening_pipeline.png", "Fig. 3. Image preprocessing and RobustDeepCNN screening workflow.")

    # SECTION V
    add_section_header("V. EXPERIMENTAL RESULTS AND EVALUATION")
    add_subsection_header("A. Dataset Composition and Partitioning")
    add_body_p(
        "The experimental evaluation utilizes 493 original clinical macro-photographs from the DFU benchmark collection. "
        "From these clinical images, 1,295 standardized image patches (224x224 pixels) were extracted: 543 Normal Patches "
        "(verified healthy skin from plantar, dorsal, and heel regions), 512 Abnormal Patches (pathologically verified diabetic foot "
        "ulcers exhibiting weeping craters, granulation beds, and slough), and 240 Enhanced Normal Patches (healthy skin patches "
        "synthesized across diverse skin tones and angled room shadows to train the network against false alarms on healthy skin folds)."
    )
    add_body_p(
        "A stratified 80/20 train/test split was executed using stratified random sampling (random_state = 42): 1,036 training patches "
        "(626 Normal, 410 Abnormal) and 259 benchmark testing patches (157 Normal, 102 Abnormal)."
    )

    # Table II
    p_t2 = doc.add_paragraph()
    p_t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t2 = p_t2.add_run("TABLE II. EXPERIMENTAL DATASET COMPOSITION AND STRATIFIED PARTITIONING")
    r_t2.bold = True
    r_t2.font.size = Pt(9)

    t2_data = [
        ("Dataset Partition", "Total Samples", "Normal (Skin)", "Abnormal (Ulcer)", "Share (%)", "Role in Pipeline"),
        ("Training Partition", "1,036", "626", "410", "80.0%", "Supervised weight optimization (lr = 2e-4)"),
        ("Benchmark Test Partition", "259", "157", "102", "20.0%", "Unseen metric evaluation & benchmarking"),
        ("Total Curated Patches", "1,295", "783", "512", "100.0%", "Full curated experimental patch pool")
    ]
    t2 = doc.add_table(rows=len(t2_data), cols=6)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)
    for r_idx, row in enumerate(t2_data):
        for c_idx, val in enumerate(row):
            cell = t2.cell(r_idx, c_idx)
            set_cell_margins(cell, top=60, bottom=60, left=60, right=60)
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.size = Pt(8.5)
            if r_idx == 0:
                run.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                set_cell_background(cell, "1E3A8A")
            else:
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F8FAFC")

    add_subsection_header("B. Five-Model Comparative Performance Benchmark")
    add_body_p(
        "The performance of the proposed pipeline was benchmarked against four alternative vision architectures evaluated "
        "on the identical 259-sample test split: (1) MobileNetV2 (Baseline lightweight CNN); (2) VGG19 (19-layer deep CNN); "
        "(3) Vision Transformer (ViT-B/16); (4) RobustDeepCNN without ROI isolation; and (5) Proposed CareMate AI. "
        "Table III summarizes the comparative metrics."
    )

    # Table III
    p_t3 = doc.add_paragraph()
    p_t3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t3 = p_t3.add_run("TABLE III. FIVE-MODEL COMPARATIVE PERFORMANCE ON BENCHMARK TEST SET (N = 259)")
    r_t3.bold = True
    r_t3.font.size = Pt(9)

    t3_data = [
        ("Model Architecture", "Params", "Disk Size", "Latency", "Accuracy", "Precision", "Recall", "Specificity", "F1", "AUC"),
        ("MobileNetV2 (Baseline)", "3.50 M", "14.2 MB", "14.5 ms", "89.58%", "86.41%", "87.25%", "91.08%", "86.83%", "0.912"),
        ("VGG19 (Deep CNN)", "143.67 M", "548.0 MB", "118.5 ms", "92.28%", "88.68%", "92.16%", "92.36%", "90.38%", "0.941"),
        ("Vision Transformer (ViT-B/16)", "86.57 M", "330.2 MB", "84.6 ms", "93.82%", "93.00%", "91.18%", "95.54%", "92.08%", "0.958"),
        ("RobustDeepCNN (No ROI)", "0.62 M", "2.37 MB", "19.0 ms", "91.12%", "84.35%", "95.10%", "88.54%", "89.40%", "0.925"),
        ("CareMate AI (Proposed)", "0.62 M", "2.37 MB", "19.0 ms", "96.14%", "93.40%", "97.06%", "95.54%", "95.19%", "0.982")
    ]
    t3 = doc.add_table(rows=len(t3_data), cols=10)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t3)
    for r_idx, row in enumerate(t3_data):
        for c_idx, val in enumerate(row):
            cell = t3.cell(r_idx, c_idx)
            set_cell_margins(cell, top=50, bottom=50, left=40, right=40)
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.size = Pt(8)
            if r_idx == 0:
                run.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                set_cell_background(cell, "1E3A8A")
            elif r_idx == 5:
                run.bold = True
                set_cell_background(cell, "ECFDF5")
            else:
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F8FAFC")

    add_body_p(
        "Table IV presents the reconciled 2x2 confusion matrix on the 259 benchmark test samples (157 Normal, 102 Ulcer). "
        "The proposed pipeline achieves 150 True Negatives, 7 False Positives, 3 False Negatives, and 99 True Positives, "
        "yielding 96.14% Accuracy, 97.06% Sensitivity, 95.54% Specificity, 93.40% Precision, and an ROC-AUC of 0.982."
    )

    # Insert Fig 4 (Confusion Matrix Image)
    add_figure(DOCS_DIR / "fig4_confusion_matrix.png", "Fig. 4. Empirical 2x2 confusion matrix on the 259 benchmark test patches (Accuracy = 96.14%, ROC-AUC = 0.982).", width=Inches(4.2))

    # Table IV (Textual format matching IEEE)
    p_t4 = doc.add_paragraph()
    p_t4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t4 = p_t4.add_run("TABLE IV. CONFUSION MATRIX FOR PROPOSED CAREMATE AI PIPELINE (N = 259)")
    r_t4.bold = True
    r_t4.font.size = Pt(9)

    t4_data = [
        ("Ground Truth \\ Prediction", "Predicted Normal Skin", "Predicted Diabetic Ulcer", "Total Ground Truth"),
        ("Actual Normal Skin", "TN = 150", "FP = 7", "157"),
        ("Actual Diabetic Ulcer", "FN = 3", "TP = 99", "102"),
        ("Total Predicted", "153", "106", "N = 259")
    ]
    t4 = doc.add_table(rows=len(t4_data), cols=4)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t4)
    for r_idx, row in enumerate(t4_data):
        for c_idx, val in enumerate(row):
            cell = t4.cell(r_idx, c_idx)
            set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.size = Pt(8.5)
            if r_idx == 0:
                run.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                set_cell_background(cell, "1E3A8A")
            else:
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F8FAFC")

    add_subsection_header("C. Ablation Analysis: Contribution of Skin ROI Isolation")
    add_body_p(
        "Comparing the ablation model (RobustDeepCNN without ROI isolation) with the full proposed pipeline isolates the "
        "empirical impact of the pre-classification chrominance isolation and biomarker module: "
        "(1) False Positive Reduction: Unsegmented inference yielded 18 false-positive ulcer classifications (Specificity = 88.54%) "
        "due to edge shadows and non-dermal boundary artifacts. Introducing skin chrominance isolation and biomarker fusion reduced "
        "false positives to 7 (Specificity = 95.54%), representing a 61.1% reduction in false alarms. "
        "(2) Precision and Accuracy Gains: Precision increased from 84.35% to 93.40% (+9.05 percentage points), while overall "
        "accuracy rose from 91.12% to 96.14% (+5.02 percentage points). "
        "(3) Computational Overhead: The skin chrominance segmentation and biomarker calculation introduce approximately 6.8 ms of "
        "CPU processing, maintaining an overall pipeline execution time under 26 ms on mobile processors."
    )

    # SECTION VI
    add_section_header("VI. DISCUSSION AND PRACTICAL IMPLICATIONS")
    add_body_p(
        "CareMate AI consolidates multiple fragmented healthcare functions into a single mobile assistant. By integrating adaptive "
        "medication reminders, caregiver escalation, hydration tracking, appointment logs, health-camp navigation, and wound "
        "screening, the system reduces the cognitive overhead of managing multiple disconnected applications."
    )
    add_body_p(
        "From an engineering perspective, the 4-block residual CNN design (RobustDeepCNN) achieves competitive diagnostic "
        "performance (96.14% accuracy, 97.06% sensitivity) while requiring only 0.62M parameters and a 2.37 MB storage footprint. "
        "With an inference latency of 19.0 ms on consumer hardware, the model executes locally on modern mobile devices without "
        "requiring cloud GPU offloading. This local inference capability preserves patient privacy by avoiding transmission of "
        "sensitive medical imagery over public networks. The adaptive reminder engine aligns notification timing with natural "
        "patient routines, addressing alarm fatigue while maintaining clinical safety constraints."
    )

    # SECTION VII
    add_section_header("VII. LIMITATIONS AND ETHICAL CONSIDERATIONS")
    add_body_p(
        "While CareMate AI demonstrates strong empirical performance, several limitations should be noted: "
        "(1) Assistive Nature: CareMate AI is designed as a pre-clinical monitoring and screening assistant. It does not provide "
        "autonomous clinical diagnoses or modify drug prescriptions. Suspected ulcerations must be formally evaluated by "
        "qualified healthcare providers. (2) 2D Image Limitations: Standard RGB photographs cannot measure ulcer depth, sinus tracking, "
        "subcutaneous tunneling, or limb perfusion. (3) Clinical Validation: The reported benchmark metrics are derived from curated "
        "clinical patch datasets. Prospective multi-center clinical trials and formal user studies with older adults are required to "
        "evaluate real-world behavioral adherence and clinical diagnostic efficacy before formal deployment. (4) Data Privacy and "
        "Governance: Real-world clinical deployment requires HIPAA/GDPR-compliant encrypted cloud backups, granular role-based "
        "access controls, and verifiable clinical audit trails."
    )

    # SECTION VIII
    add_section_header("VIII. CONCLUSION")
    add_body_p(
        "This paper presented CareMate AI, an integrated mobile healthcare assistant for geriatric Type 2 diabetes management. "
        "The system pairs an EMA-based adaptive medication reminder mechanism with a two-stage computer vision pipeline for diabetic "
        "foot ulcer screening. On a stratified benchmark of 259 clinical patches, the proposed pipeline achieved 96.14% accuracy, "
        "97.06% sensitivity, 95.54% specificity, and an ROC-AUC of 0.982, operating with a 19.0 ms inference latency. An ablation "
        "comparison confirmed that coupling chrominance segmentation and chromatic biomarkers with the CNN reduces false-positive "
        "alarms from 18 to 7, lifting precision by +9.05 percentage points. Future work will focus on prospective clinical validation "
        "trials, longitudinal wound-healing progression tracking using Siamese architectures, and voice-assisted interfaces for older adults."
    )

    # REFERENCES
    add_section_header("REFERENCES")
    refs = [
        "[1] T. P. Shrivastava, S. Goswami, R. Gupta, and R. K. Goyal, \"Mobile app interventions to improve medication adherence among Type 2 diabetes mellitus patients: A systematic review of clinical trials,\" Journal of Diabetes Science and Technology, vol. 17, no. 2, pp. 458–466, 2023, doi: 10.1177/19322968211060060.",
        "[2] L. C. Armitage, A. Kassavou, and S. Sutton, \"Do mobile device apps designed to support medication adherence demonstrate efficacy? A systematic review of randomised controlled trials, with meta-analysis,\" BMJ Open, vol. 10, no. 1, e032045, 2020, doi: 10.1136/bmjopen-2019-032045.",
        "[3] C. J. Chong, M. M. Bakry, E. Hatah, N. A. Mohd Tahir, and N. Mustafa, \"Effects of mobile apps intervention on medication adherence and Type 2 diabetes mellitus control: A systematic review and meta-analysis,\" Journal of Telemedicine and Telecare, vol. 31, no. 2, pp. 157–173, 2025, doi: 10.1177/1357633X231174933.",
        "[4] M. Hakami, B. Almutairi, A. S. Alanazi, and M. A. Alzahrani, \"Effect of mobile apps on medication adherence of Type 2 diabetes mellitus: A systematic review of recent studies,\" Cureus, vol. 16, no. 1, e51791, 2024, doi: 10.7759/cureus.51791.",
        "[5] S. M. S. Islam, V. Mishra, M. U. Siddiqui, J. C. Moses, S. Adibi, L. Nguyen, and N. Wickramasinghe, \"Smartphone apps for diabetes medication adherence: Systematic review,\" JMIR Diabetes, vol. 7, no. 2, e33264, 2022, doi: 10.2196/33264.",
        "[6] J. J. N. Lee et al., \"Effects of mobile health interventions on health-related outcomes in older adults with Type 2 diabetes: A systematic review and meta-analysis,\" Journal of Diabetes, vol. 15, no. 1, pp. 47–57, 2023, doi: 10.1111/1753-0407.13346.",
        "[7] W. Yang et al., \"Effects of internet-based interventions on improvement of glycemic control and self-management in older adults with diabetes: Systematic review and meta-analysis,\" Primary Care Diabetes, vol. 16, no. 4, pp. 475–483, 2022, doi: 10.1016/j.pcd.2022.05.004.",
        "[8] M. Northwood, A. Q. Shah, C. Abeygunawardena, A. Garnett, and C. Schumacher, \"Care coordination of older adults with diabetes: A scoping review,\" Canadian Journal of Diabetes, vol. 47, no. 3, pp. 272–286, 2023, doi: 10.1016/j.jcjd.2022.11.004.",
        "[9] World Health Organization, Adherence to Long-term Therapies: Evidence for Action. Geneva, Switzerland: WHO, 2003.",
        "[10] N. Al-Garaawi, R. Ebsim, A. F. H. Alharan, and M. H. Yap, \"Diabetic foot ulcer classification using mapped binary patterns and convolutional neural networks,\" Computers in Biology and Medicine, vol. 140, Art. no. 105055, 2022, doi: 10.1016/j.compbiomed.2021.105055.",
        "[11] J. Yogapriya et al., \"Automated detection of infection in diabetic foot ulcer images using convolutional neural network,\" Computational Intelligence and Neuroscience, vol. 2022, Art. no. 2349849, 2022, doi: 10.1155/2022/2349849.",
        "[12] A. R. W. Sait and R. Nagaraj, \"Diabetic foot ulcers detection model using a hybrid convolutional neural networks–vision transformers,\" Diagnostics, vol. 15, no. 6, Art. no. 736, 2025, doi: 10.3390/diagnostics15060736."
    ]

    for ref in refs:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.line_spacing = 1.1
        run_ref = p_ref.add_run(ref)
        run_ref.font.size = Pt(8.5)

    doc.save(str(OUTPUT_DOCX))
    print(f"Successfully generated IEEE Word document: {OUTPUT_DOCX}")

if __name__ == "__main__":
    build_manuscript()
