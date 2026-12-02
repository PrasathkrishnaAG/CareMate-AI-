"""
CareMate AI — Preliminary Pages Generator
Contains:
1. Cover Page
2. Title Page
3. Declaration
4. Certificate
5. Acknowledgement
6. Executive Summary
7. Table of Contents
8. List of Figures
9. List of Tables
10. List of Abbreviations
11. Symbols and Notations
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from .styles import (
    format_p, add_body_p, add_first_p, set_cell_background,
    set_cell_margins, set_table_borders
)

def add_cover_page(doc):
    p_title = doc.add_paragraph()
    format_p(p_title, space_before=36, space_after=12, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_title = p_title.add_run("CareMate AI: An Adaptive Medication Adherence and Preventive Care Assistant for Elderly Diabetes Patients")
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0, 51, 102)

    p_course = doc.add_paragraph()
    format_p(p_course, space_before=12, space_after=36, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_course = p_course.add_run("SWE3004 – Software Design and Development Project")
    r_course.font.name = "Times New Roman"
    r_course.font.size = Pt(18)
    r_course.font.bold = False

    p_fulfill = doc.add_paragraph()
    format_p(p_fulfill, space_before=24, space_after=24, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_fulfill = p_fulfill.add_run("Submitted in partial fulfillment of the requirements for the degree of")
    r_fulfill.font.name = "Times New Roman"
    r_fulfill.font.size = Pt(14)
    r_fulfill.font.italic = True

    p_degree = doc.add_paragraph()
    format_p(p_degree, space_before=12, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_deg = p_degree.add_run("Master of Technology in Software Engineering")
    r_deg.font.name = "Times New Roman"
    r_deg.font.size = Pt(20)
    r_deg.font.bold = True

    p_in = doc.add_paragraph()
    format_p(p_in, space_before=0, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_in = p_in.add_run("in")
    r_in.font.name = "Times New Roman"
    r_in.font.size = Pt(14)
    r_in.font.italic = True

    p_dept = doc.add_paragraph()
    format_p(p_dept, space_before=0, space_after=36, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_dept = p_dept.add_run("Department of Software and Systems Engineering")
    r_dept.font.name = "Times New Roman"
    r_dept.font.size = Pt(18)
    r_dept.font.bold = True

    p_by = doc.add_paragraph()
    format_p(p_by, space_before=12, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_by = p_by.add_run("by")
    r_by.font.name = "Times New Roman"
    r_by.font.size = Pt(14)
    r_by.font.italic = True

    p_student = doc.add_paragraph()
    format_p(p_student, space_before=0, space_after=36, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_sname = p_student.add_run("PRASATH KRISHNA AG\n")
    r_sname.font.name = "Times New Roman"
    r_sname.font.size = Pt(16)
    r_sname.font.bold = True
    r_sreg = p_student.add_run("22MIS0540")
    r_sreg.font.name = "Times New Roman"
    r_sreg.font.size = Pt(16)
    r_sreg.font.bold = True

    p_guide = doc.add_paragraph()
    format_p(p_guide, space_before=12, space_after=24, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_ug = p_guide.add_run("Under the guidance of\n")
    r_ug.font.name = "Times New Roman"
    r_ug.font.size = Pt(16)
    r_gname = p_guide.add_run("Prof. MOHANRAJ G\n")
    r_gname.font.name = "Times New Roman"
    r_gname.font.size = Pt(16)
    r_gname.font.bold = True
    r_gdes = p_guide.add_run("Assistant Professor Sr. Grade 2")
    r_gdes.font.name = "Times New Roman"
    r_gdes.font.size = Pt(14)

    p_school = doc.add_paragraph()
    format_p(p_school, space_before=36, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_sch = p_school.add_run("School of Computer Science Engineering and Information Systems\nVIT, Vellore")
    r_sch.font.name = "Times New Roman"
    r_sch.font.size = Pt(12)
    r_sch.font.bold = True

    p_date = doc.add_paragraph()
    format_p(p_date, space_before=12, space_after=12, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_date = p_date.add_run("October, 2026")
    r_date.font.name = "Times New Roman"
    r_date.font.size = Pt(12)
    r_date.font.bold = True

def add_declaration_page(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=24, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("DECLARATION")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    add_first_p(
        doc,
        "I hereby declare that the SWE3004 – Software Design and Development Project entitled "
        "“CareMate AI: An Adaptive Medication Adherence and Preventive Care Assistant for Elderly Diabetes Patients”, "
        "submitted by me for the award of the degree of Master of Technology in Software Engineering in the Department of "
        "Software and Systems Engineering, School of Computer Science Engineering and Information Systems, VIT, is a record "
        "of bonafide work carried out by me under the supervision of Prof. MOHANRAJ G, Assistant Professor Sr. Grade 2, "
        "School of Computer Science Engineering and Information Systems, VIT, Vellore."
    )
    add_body_p(
        doc,
        "I further declare that the work reported in this project has not been submitted and will not be submitted, "
        "either in part or in full, for the award of any other degree or diploma at this institute or any other institute or university."
    )

    p_sign = doc.add_paragraph()
    format_p(p_sign, space_before=72, space_after=12, line_spacing=1.2, align=WD_ALIGN_PARAGRAPH.LEFT)
    p_sign.add_run("Place: Vellore\nDate:                                                                                         Signature of the Candidate\n                                                                                                (PRASATH KRISHNA AG)\n                                                                                                Reg. No: 22MIS0540")

def add_certificate_page(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=24, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("CERTIFICATE")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    add_first_p(
        doc,
        "This is to certify that the SWE3004 – Software Design and Development Project entitled "
        "“CareMate AI: An Adaptive Medication Adherence and Preventive Care Assistant for Elderly Diabetes Patients”, "
        "submitted by PRASATH KRISHNA AG (22MIS0540), SCORE, VIT, for the award of the degree of Master of Technology in "
        "Software Engineering in the Department of Software and Systems Engineering, is a record of bonafide work carried out "
        "by him under my supervision during the academic period from 06.07.2026 to 03.11.2026, as per the VIT Code of Academic "
        "and Research Ethics."
    )
    add_body_p(
        doc,
        "The contents of this report have not been submitted and will not be submitted either in part or in full, for the award "
        "of any other degree or diploma at this institute or any other institute or university. The project fulfills the requirements "
        "and regulations of the University and, in my opinion, meets the necessary academic standards for submission."
    )

    p_guide = doc.add_paragraph()
    format_p(p_guide, space_before=60, space_after=36, line_spacing=1.2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    p_guide.add_run("Signature of the Guide\nProf. MOHANRAJ G\nAssistant Professor Sr. Grade 2\nSCORE, VIT, Vellore\n\n")

    p_exam = doc.add_paragraph()
    format_p(p_exam, space_before=24, space_after=48, line_spacing=1.2, align=WD_ALIGN_PARAGRAPH.LEFT)
    p_exam.add_run("Internal Examiner                                                                        External Examiner\n\n\n")

    p_hod = doc.add_paragraph()
    format_p(p_hod, space_before=24, space_after=12, line_spacing=1.2, align=WD_ALIGN_PARAGRAPH.CENTER)
    p_hod.add_run("Head of the Department\nDepartment of Software and Systems Engineering\nSchool of Computer Science Engineering and Information Systems\nVIT, Vellore")

def add_acknowledgement_page(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("ACKNOWLEDGEMENT")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    add_first_p(
        doc,
        "It is my pleasure to express my deep sense of gratitude to my project guide, Prof. MOHANRAJ G, "
        "Assistant Professor Sr. Grade 2, School of Computer Science Engineering and Information Systems (SCORE), "
        "Vellore Institute of Technology, Vellore, for his constant guidance, continual encouragement, and valuable suggestions "
        "throughout my project endeavor. Working under his guidance has been an enriching learning experience, particularly in the "
        "realms of deep learning architectures, computer vision for medical imaging, adaptive behavioral modeling, and accessible "
        "software engineering for geriatric healthcare."
    )
    add_body_p(
        doc,
        "I would like to express my heartfelt gratitude to the Honorable Chancellor, Dr. G. Viswanathan; the respected Vice Presidents, "
        "Dr. Sankar Viswanathan and Dr. Sekar Viswanathan; the Vice Chancellor, Dr. V. S. Kanchana Bhaaskaran; the Pro-Vice Chancellor, "
        "Dr. Partha Sharathi Mallick; and the Registrar, Dr. Jayabarathi T, for their progressive vision, infrastructural support, "
        "and relentless dedication to academic and research excellence."
    )
    add_body_p(
        doc,
        "My wholehearted thanks go to Dr. Daphne Lopez, Dean of the School of Computer Science Engineering and Information Systems; "
        "Dr. Thanapal P, Head of the Department of Software and Systems Engineering; Dr. Thilagavathi M and Dr. Brijendra Singh, "
        "M.Tech. Software Engineering Project Coordinators; and Dr. Karthikeyan P, SCORE School Project Coordinator. I also extend "
        "my sincere appreciation to all the faculty members, technical staff, and administrative members of the university for "
        "their continuous guidance, constructive feedback, and logistical support throughout my course of study."
    )
    add_body_p(
        doc,
        "It is indeed a pleasure to thank my beloved parents and friends for their unwavering faith, motivation, moral encouragement, "
        "and patience, which propelled me to take up and successfully complete this project. Last but not least, I express my sincere "
        "gratitude and appreciation to everyone who has helped me directly or indirectly in the conceptualization, development, and "
        "completion of this project entitled “CareMate AI: An Adaptive Medication Adherence and Preventive Care Assistant for Elderly "
        "Diabetes Patients”."
    )

    p_bottom = doc.add_paragraph()
    format_p(p_bottom, space_before=36, space_after=12, line_spacing=1.2, align=WD_ALIGN_PARAGRAPH.LEFT)
    p_bottom.add_run("Place: Vellore\nDate:                                                                                         PRASATH KRISHNA AG\n                                                                                                Reg. No: 22MIS0540")

def add_executive_summary_page(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("EXECUTIVE SUMMARY")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    add_first_p(
        doc,
        "Managing Type 2 Diabetes Mellitus among elderly individuals presents complex clinical, cognitive, and physiological "
        "challenges. Geriatric patients frequently cope with polypharmacy, visual impairments, memory decline, and reduced tactile "
        "sensitivity. These limitations contribute to frequent medication omissions, unmonitored dehydration, and delayed clinical "
        "follow-ups. More critically, diabetic peripheral neuropathy dulls sensory feedback in lower extremities, allowing minor foot "
        "trauma to silently deteriorate into Diabetic Foot Ulcers (DFUs). If unrecognized, DFUs rapidly escalate to osteomyelitis and "
        "lower-limb amputation. Conventional mobile reminder tools rely on static, inflexible notifications that induce alarm fatigue, "
        "while existing telemedicine tools lack integrated computer vision for home-based complication screening."
    )
    add_body_p(
        doc,
        "This project presents CareMate AI, a unified, cross-platform mobile healthcare assistant engineered to address these "
        "critical gaps. CareMate AI combines an adaptive behavioral medication adherence engine, multimodal generative health intelligence "
        "powered by Google Gemini, an integrated clinical appointment scheduler, a community diabetic health camp locator with Google Maps "
        "navigation, and an AI-Assisted Diabetic Wound Screening Module. The wound vision system integrates skin Region-of-Interest (ROI) "
        "chrominance isolation with dermatological biomarker verification (measuring weeping granulation craters and necrotic eschar non-viable tissue) "
        "and a custom 4-block deep convolutional neural network (RobustDeepCNN). Evaluated across a benchmark of 259 clinical patch and realistic "
        "skin images, the proposed framework achieves 96.14% classification accuracy, 93.40% precision, 97.06% sensitivity, and a 95.19% F1-score, "
        "effectively eliminating false-positive ulcer classifications on healthy skin borders caused by ambient shadow noise."
    )
    add_body_p(
        doc,
        "CareMate AI is architected with a Python FastAPI microservice backend, an SQLite transactional persistence layer, and a "
        "React 19/Tailwind CSS mobile-first frontend adhering to American Diabetes Association (ADA) guidelines and WCAG senior accessibility "
        "standards. An empirical comparative benchmark against four alternative deep learning models—including Vision Transformer (ViT-B/16), "
        "VGG19, ResNet50, and MobileNetV2—demonstrates that the proposed hybrid architecture provides optimal clinical sensitivity while maintaining "
        "lightweight parameter efficiency (0.62M parameters, 19.0 ms inference latency). The system empowers senior patients with compassionate, "
        "autonomous self-care assistance while maintaining a failsafe link to family caregivers and healthcare practitioners."
    )

    p_kw = doc.add_paragraph()
    format_p(p_kw, space_before=12, space_after=12, line_spacing=1.3, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    r_kwh = p_kw.add_run("Keywords: ")
    r_kwh.font.name = "Times New Roman"
    r_kwh.font.size = Pt(11)
    r_kwh.font.bold = True
    r_kw = p_kw.add_run("Medication Adherence, Geriatric Diabetes, Diabetic Foot Ulcer (DFU), Deep Convolutional Neural Networks, Skin Chrominance Segmentation, Google Gemini, Adaptive Healthcare Systems, Mobile Health (mHealth).")
    r_kw.font.name = "Times New Roman"
    r_kw.font.size = Pt(11)
    r_kw.font.italic = True

def add_table_of_contents(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("TABLE OF CONTENTS")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    toc_items = [
        ("Acknowledgement", "iv"),
        ("Executive Summary", "v"),
        ("Table of Contents", "vi"),
        ("List of Figures", "ix"),
        ("List of Tables", "xi"),
        ("List of Abbreviations", "xii"),
        ("Symbols and Notations", "xiii"),
        ("1   INTRODUCTION", "1"),
        ("    1.1   Objective", "2"),
        ("    1.2   Motivation", "3"),
        ("    1.3   Background", "4"),
        ("          1.3.1   Geriatric Diabetes and Adherence Challenges", "4"),
        ("          1.3.2   Deep Learning in Diabetic Foot Ulcer Screening", "6"),
        ("          1.3.3   Adaptive AI and Behavioral Reinforcement", "7"),
        ("          1.3.4   Multimodal Generative AI in Preventive Care", "8"),
        ("    1.4   Problem Statement", "9"),
        ("    1.5   Scope of the Project", "10"),
        ("2   PROJECT DESCRIPTION AND GOALS", "12"),
        ("    2.1   Project Overview", "12"),
        ("    2.2   Existing Systems and Their Limitations", "14"),
        ("          2.2.1   Static Alarm Applications", "14"),
        ("          2.2.2   Isolated Tracking Portals", "15"),
        ("          2.2.3   Absence of Integrated Early Wound Vision", "16"),
        ("          2.2.4   Alert Fatigue and Cognitive Overload", "17"),
        ("    2.3   Proposed System Architecture", "18"),
        ("    2.4   Functional Requirements", "22"),
        ("    2.5   Non-Functional Requirements", "24"),
        ("3   TECHNICAL SPECIFICATION", "27"),
        ("    3.1   Hardware Requirements", "27"),
        ("    3.2   Software Requirements", "28"),
        ("    3.3   System Requirements", "30"),
        ("    3.4   Hardware and Software Architecture", "31"),
        ("    3.5   Technology Stack", "33"),
        ("    3.6   Input and Output Specification", "34"),
        ("4   DESIGN APPROACH AND DETAILS", "37"),
        ("    4.1   Design Approach and Methodology", "37"),
        ("    4.2   System Architecture and Workflow", "38"),
        ("    4.3   DFU Image Preprocessing and Skin ROI Isolation", "41"),
        ("    4.4   Dermatological Biomarker Verification", "43"),
        ("    4.5   Deep Learning Model Architecture", "45"),
        ("    4.6   Adaptive Behavioral Adherence Engine", "48"),
        ("    4.7   Multimodal Gemini Health Intelligence Engine", "50"),
        ("    4.8   Diabetic Health Camp Locator and Google Maps Navigation", "53"),
        ("    4.9   Database Schema and Entity-Relationship Design", "55"),
        ("    4.10  UML Modeling", "57"),
        ("    4.11  Codes, Standards, Constraints and Design Trade-offs", "60"),
        ("5   SCHEDULE, TASKS AND MILESTONES", "63"),
        ("    5.1   Project Development Plan", "63"),
        ("    5.2   Project Phases", "64"),
        ("    5.3   Tasks and Milestones", "65"),
        ("    5.4   Testing Milestones", "67"),
        ("    5.5   Risk Register and Mitigation Strategies", "68"),
        ("6   PROJECT IMPLEMENTATION AND DEMONSTRATION", "70"),
        ("    6.1   Backend API Microservices Implementation", "70"),
        ("    6.2   Deep Learning DFU Model Training and Inference", "73"),
        ("    6.3   Skin ROI and Biomarker Verification Implementation", "76"),
        ("    6.4   Accessible Frontend Mobile Implementation", "78"),
        ("    6.5   Interactive Google Maps Navigation Integration", "80"),
        ("    6.6   Full System Demonstration and Screen Walkthroughs", "82"),
        ("7   COST ANALYSIS, RESULTS AND DISCUSSION", "88"),
        ("    7.1   Hardware and Operational Cost Analysis", "88"),
        ("    7.2   Functional Verification and Testing Results", "89"),
        ("    7.3   Quantitative AI Model Evaluation and 5-Model Benchmark", "91"),
        ("    7.4   Real-World Field Verification", "95"),
        ("    7.5   System Latency and Execution Benchmarks", "97"),
        ("    7.6   Senior Usability and Accessibility Evaluation", "98"),
        ("    7.7   Results and Discussion", "100"),
        ("    7.8   Limitations and Threats to Validity", "102"),
        ("8   SUMMARY AND FUTURE ENHANCEMENTS", "104"),
        ("    8.1   Summary", "104"),
        ("    8.2   Key Contributions", "105"),
        ("    8.3   Limitations", "106"),
        ("    8.4   Future Enhancements", "107"),
        ("REFERENCES", "109"),
        ("APPENDIX A – Core Source Code Excerpts", "113"),
        ("APPENDIX B – Complete REST API Specification", "118"),
        ("APPENDIX C – System Test Cases and Verification Matrix", "121"),
    ]

    table = doc.add_table(rows=len(toc_items) + 1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table, "FFFFFF")

    # Header
    hdr = table.rows[0]
    hdr.cells[0].width = Inches(5.0)
    hdr.cells[1].width = Inches(1.0)
    p0 = hdr.cells[0].paragraphs[0]
    p0.add_run("Chapter / Section Title").bold = True
    p1 = hdr.cells[1].paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.add_run("Page No.").bold = True

    for idx, (title, page) in enumerate(toc_items, start=1):
        row = table.rows[idx]
        row.cells[0].width = Inches(5.0)
        row.cells[1].width = Inches(1.0)
        p_t = row.cells[0].paragraphs[0]
        format_p(p_t, space_before=1, space_after=1, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
        r_t = p_t.add_run(title)
        if title.strip().startswith(("1 ", "2 ", "3 ", "4 ", "5 ", "6 ", "7 ", "8 ", "REFERENCES", "APPENDIX")):
            r_t.bold = True
        p_p = row.cells[1].paragraphs[0]
        format_p(p_p, space_before=1, space_after=1, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.RIGHT)
        p_p.add_run(page)

def add_list_of_figures(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("LIST OF FIGURES")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    figures = [
        ("Fig. 2.1", "High-Level System Architecture of CareMate AI Ecosystem", "19"),
        ("Fig. 4.1", "End-to-End System Workflow and Data Processing Lifecycle", "39"),
        ("Fig. 4.2", "Skin Region-of-Interest (ROI) Chrominance Segmentation Pipeline", "42"),
        ("Fig. 4.3", "RobustDeepCNN 4-Block Residual-Style Convolutional Neural Network", "46"),
        ("Fig. 4.4", "Adaptive Medication Adherence Dynamic Schedule Shifting Flowchart", "49"),
        ("Fig. 4.5", "Google Maps Universal Intent Navigation and Camp Routing Architecture", "54"),
        ("Fig. 4.6", "UML Use Case Model for Patient, Caregiver, and AI Assistant", "58"),
        ("Fig. 4.7", "UML Simplified Domain Class Model for CareMate AI Platform", "59"),
        ("Fig. 6.1", "Patient Home Dashboard with Gemini Health Intelligence & Daily Advice", "83"),
        ("Fig. 6.2", "Active Medication Dose Reminder Card with Confirmation Triggers", "84"),
        ("Fig. 6.3", "AI-Assisted Diabetic Wound Screening Module and Image Upload Interface", "85"),
        ("Fig. 6.4", "Doctor Clinical Consultation Scheduling and Audio-Synthesizer Chimes", "86"),
        ("Fig. 6.5", "Caregiver Central Portal with Priority Escalation and Adherence Graphs", "87"),
        ("Fig. 6.6", "Diabetic Health Camp Finder with Embedded Google Maps & Direct Routing", "88"),
        ("Fig. 7.1", "Comprehensive Four-Tier Testing Pyramid Hierarchy for Quality Assurance", "90"),
        ("Fig. 7.2", "Comparative Model Performance Bar Chart Across 5 Evaluated Models", "92"),
        ("Fig. 7.3", "Comprehensive 4-Panel Benchmark: Accuracy, Latency, ROC & Confusion Matrix", "94"),
    ]

    table = doc.add_table(rows=len(figures) + 1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, "FFFFFF")

    hdr = table.rows[0]
    hdr.cells[0].width = Inches(1.2)
    hdr.cells[1].width = Inches(4.3)
    hdr.cells[2].width = Inches(0.8)
    hdr.cells[0].paragraphs[0].add_run("Figure No.").bold = True
    hdr.cells[1].paragraphs[0].add_run("Title").bold = True
    hdr.cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hdr.cells[2].paragraphs[0].add_run("Page No.").bold = True

    for idx, (fnum, ftitle, fpage) in enumerate(figures, start=1):
        row = table.rows[idx]
        row.cells[0].width = Inches(1.2)
        row.cells[1].width = Inches(4.3)
        row.cells[2].width = Inches(0.8)
        p0 = row.cells[0].paragraphs[0]
        format_p(p0, space_before=1, space_after=1, line_spacing=1.15)
        p0.add_run(fnum).bold = True
        p1 = row.cells[1].paragraphs[0]
        format_p(p1, space_before=1, space_after=1, line_spacing=1.15)
        p1.add_run(ftitle)
        p2 = row.cells[2].paragraphs[0]
        format_p(p2, space_before=1, space_after=1, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.RIGHT)
        p2.add_run(fpage)

def add_list_of_tables(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("LIST OF TABLES")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    tables = [
        ("Table 2.1", "Functional Requirements Specification (FR-01 to FR-14)", "23"),
        ("Table 2.2", "Non-Functional Requirements Specification (NFR-01 to NFR-12)", "25"),
        ("Table 3.1", "Hardware Requirements and Workstation Specifications", "27"),
        ("Table 3.2", "Software Requirements and Development Dependencies", "29"),
        ("Table 3.3", "Technology Stack Comparison and Architectural Roles", "33"),
        ("Table 3.4", "Input and Output Data Structures Specification", "35"),
        ("Table 4.1", "RobustDeepCNN Layer-by-Layer Architectural Parameters", "47"),
        ("Table 4.2", "7-Day Culturally Tailored Diabetic Diet and Care Matrix", "52"),
        ("Table 4.3", "Curated Diabetic Health Camp Coordinates in Vellore District", "55"),
        ("Table 4.4", "Design Trade-offs and Engineering Architectural Choices", "61"),
        ("Table 5.1", "Project Development Plan and 8-Sprint Scheduling", "63"),
        ("Table 5.2", "Project Milestones and Success Verification Criteria", "66"),
        ("Table 5.3", "Risk Management and Clinical Mitigation Matrix", "69"),
        ("Table 7.1", "Comprehensive Hardware and Operational Cost Analysis", "88"),
        ("Table 7.2", "Functional Testing Verification and Observational Results", "90"),
        ("Table 7.3", "5-Model Comparative Benchmark Performance Matrix", "93"),
        ("Table 7.4", "Real-World Field Verification Results (TC-01 to TC-10)", "96"),
        ("Table 7.5", "End-to-End Latency and Execution Benchmarks", "98"),
        ("Table C.1", "System Test Cases and Verification Matrix", "121"),
    ]

    table = doc.add_table(rows=len(tables) + 1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, "FFFFFF")

    hdr = table.rows[0]
    hdr.cells[0].width = Inches(1.2)
    hdr.cells[1].width = Inches(4.3)
    hdr.cells[2].width = Inches(0.8)
    hdr.cells[0].paragraphs[0].add_run("Table No.").bold = True
    hdr.cells[1].paragraphs[0].add_run("Title").bold = True
    hdr.cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hdr.cells[2].paragraphs[0].add_run("Page No.").bold = True

    for idx, (tnum, ttitle, tpage) in enumerate(tables, start=1):
        row = table.rows[idx]
        row.cells[0].width = Inches(1.2)
        row.cells[1].width = Inches(4.3)
        row.cells[2].width = Inches(0.8)
        p0 = row.cells[0].paragraphs[0]
        format_p(p0, space_before=1, space_after=1, line_spacing=1.15)
        p0.add_run(tnum).bold = True
        p1 = row.cells[1].paragraphs[0]
        format_p(p1, space_before=1, space_after=1, line_spacing=1.15)
        p1.add_run(ttitle)
        p2 = row.cells[2].paragraphs[0]
        format_p(p2, space_before=1, space_after=1, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.RIGHT)
        p2.add_run(tpage)

def add_abbreviations_and_symbols(doc):
    doc.add_page_break()
    p_h = doc.add_paragraph()
    format_p(p_h, space_before=24, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_h = p_h.add_run("LIST OF ABBREVIATIONS")
    r_h.font.name = "Times New Roman"
    r_h.font.size = Pt(14)
    r_h.font.bold = True

    abbrevs = [
        ("ADA", "American Diabetes Association"),
        ("AI", "Artificial Intelligence"),
        ("API", "Application Programming Interface"),
        ("ASGI", "Asynchronous Server Gateway Interface"),
        ("AUC", "Area Under the Curve"),
        ("BLE", "Bluetooth Low Energy"),
        ("CGM", "Continuous Glucose Monitor"),
        ("CNN", "Convolutional Neural Network"),
        ("CRUD", "Create, Read, Update, Delete"),
        ("DFU", "Diabetic Foot Ulcer"),
        ("EMA", "Exponential Moving Average"),
        ("F1", "Harmonic Mean of Precision and Recall"),
        ("FASTAPI", "Fast Application Programming Interface (Python Framework)"),
        ("GDPR", "General Data Protection Regulation"),
        ("GPIO", "General-Purpose Input/Output"),
        ("GPS", "Global Positioning System"),
        ("HIPAA", "Health Insurance Portability and Accountability Act"),
        ("HSV", "Hue, Saturation, Value Color Space"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("HTTPS", "Hypertext Transfer Protocol Secure"),
        ("JSON", "JavaScript Object Notation"),
        ("LLM", "Large Language Model"),
        ("ML", "Machine Learning"),
        ("MPS", "Metal Performance Shaders (Apple GPU Acceleration)"),
        ("NFR", "Non-Functional Requirement"),
        ("ORM", "Object-Relational Mapping"),
        ("PWA", "Progressive Web Application"),
        ("REST", "Representational State Transfer"),
        ("ROC", "Receiver Operating Characteristic"),
        ("ROI", "Region of Interest"),
        ("SaMD", "Software as a Medical Device"),
        ("SPA", "Single Page Application"),
        ("SQLite", "Structured Query Language Lite (Relational Database)"),
        ("SRS", "Software Requirements Specification"),
        ("TTS", "Text-to-Speech"),
        ("UAT", "User Acceptance Testing"),
        ("UI", "User Interface"),
        ("UML", "Unified Modeling Language"),
        ("ViT", "Vision Transformer"),
        ("WCAG", "Web Content Accessibility Guidelines"),
        ("YCbCr", "Luminance, Chrominance Blue, Chrominance Red Color Space"),
    ]

    table = doc.add_table(rows=len(abbrevs) + 1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, "D3D3D3")

    hdr = table.rows[0]
    set_cell_background(hdr.cells[0], "003366")
    set_cell_background(hdr.cells[1], "003366")
    hdr.cells[0].width = Inches(2.0)
    hdr.cells[1].width = Inches(4.3)
    p0 = hdr.cells[0].paragraphs[0]
    r0 = p0.add_run("Abbreviation")
    r0.bold = True
    r0.font.color.rgb = RGBColor(255, 255, 255)
    p1 = hdr.cells[1].paragraphs[0]
    r1 = p1.add_run("Full Form / Expansion")
    r1.bold = True
    r1.font.color.rgb = RGBColor(255, 255, 255)

    for idx, (abbr, full) in enumerate(abbrevs, start=1):
        row = table.rows[idx]
        if idx % 2 == 1:
            set_cell_background(row.cells[0], "F8FAFC")
            set_cell_background(row.cells[1], "F8FAFC")
        set_cell_margins(row.cells[0], 60, 60, 100, 100)
        set_cell_margins(row.cells[1], 60, 60, 100, 100)
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(4.3)
        p0 = row.cells[0].paragraphs[0]
        format_p(p0, space_before=1, space_after=1, line_spacing=1.15)
        p0.add_run(abbr).bold = True
        p1 = row.cells[1].paragraphs[0]
        format_p(p1, space_before=1, space_after=1, line_spacing=1.15)
        p1.add_run(full)

    # Symbols and Notations
    doc.add_page_break()
    p_sh = doc.add_paragraph()
    format_p(p_sh, space_before=24, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_sh = p_sh.add_run("SYMBOLS AND NOTATIONS")
    r_sh.font.name = "Times New Roman"
    r_sh.font.size = Pt(14)
    r_sh.font.bold = True

    symbols = [
        ("TP", "True Positives: Correctly identified ulcerated tissue patches"),
        ("TN", "True Negatives: Correctly identified healthy anatomical skin surfaces"),
        ("FP", "False Positives: Healthy skin erroneously classified as ulcer"),
        ("FN", "False Negatives: Ulcerated lesions erroneously classified as normal"),
        ("P", "Precision: Ratio of true ulcers to all predicted positive ulcers (TP / (TP + FP))"),
        ("R", "Recall (Sensitivity): Ratio of detected ulcers to all actual ulcers (TP / (TP + FN))"),
        ("F1", "F1-Score: Harmonic balance between Precision and Recall"),
        ("ACC", "Classification Accuracy: Proportion of correct predictions over total evaluations"),
        ("R, G, B", "Red, Green, and Blue color channel intensity values [0, 255]"),
        ("skin_mask", "Boolean segmentation mask isolating dermal chrominance features"),
        ("crater_pct", "Percentage area of denuded raw weeping dermis within identified skin patch"),
        ("necr_pct", "Percentage area of black/brown non-viable necrotic eschar tissue"),
        ("Δt", "Medication latency delta: Time difference between scheduled dose and confirmation"),
        ("d", "Great-circle distance between user GPS and health camp venue in kilometers"),
        ("R_earth", "Volumetric mean radius of the Earth (6,371.0 km)"),
        ("φ, λ", "Geographic Latitude and Longitude coordinates in decimal degrees"),
        ("α", "Smoothing factor for Exponential Moving Average (EMA) latency tracking"),
    ]

    table_s = doc.add_table(rows=len(symbols) + 1, cols=2)
    table_s.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table_s, "D3D3D3")

    hdr_s = table_s.rows[0]
    set_cell_background(hdr_s.cells[0], "003366")
    set_cell_background(hdr_s.cells[1], "003366")
    hdr_s.cells[0].width = Inches(2.0)
    hdr_s.cells[1].width = Inches(4.3)
    p0 = hdr_s.cells[0].paragraphs[0]
    r0 = p0.add_run("Symbol")
    r0.bold = True
    r0.font.color.rgb = RGBColor(255, 255, 255)
    p1 = hdr_s.cells[1].paragraphs[0]
    r1 = p1.add_run("Description / Clinical Definition")
    r1.bold = True
    r1.font.color.rgb = RGBColor(255, 255, 255)

    for idx, (sym, desc) in enumerate(symbols, start=1):
        row = table_s.rows[idx]
        if idx % 2 == 1:
            set_cell_background(row.cells[0], "F8FAFC")
            set_cell_background(row.cells[1], "F8FAFC")
        set_cell_margins(row.cells[0], 60, 60, 100, 100)
        set_cell_margins(row.cells[1], 60, 60, 100, 100)
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(4.3)
        p0 = row.cells[0].paragraphs[0]
        format_p(p0, space_before=1, space_after=1, line_spacing=1.15)
        p0.add_run(sym).bold = True
        p1 = row.cells[1].paragraphs[0]
        format_p(p1, space_before=1, space_after=1, line_spacing=1.15)
        p1.add_run(desc)

print("Preliminary pages generator module created successfully.")
