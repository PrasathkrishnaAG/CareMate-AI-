"""
CareMate AI — Chapter 1: Introduction
Comprehensive, humanized, and academically rigorous chapter.
"""

from .styles import (
    add_chapter_heading, add_h2, add_h3, add_body_p, add_first_p, add_bullet_point
)

def build_chapter_1(doc):
    add_chapter_heading(doc, 1, "Introduction")

    add_first_p(
        doc,
        "Diabetes Mellitus represents one of the most pervasive, debilitating, and economically burdensome chronic metabolic "
        "disorders of the modern era. Characterized by persistent hyperglycemia resulting from progressive defects in insulin secretion, "
        "insulin action, or both, diabetes affects over 537 million adults globally, with projections indicating an escalation beyond "
        "783 million individuals by 2045 according to the International Diabetes Federation (IDF). Among the affected demographic, "
        "the geriatric population—individuals aged 60 years and above—bears a disproportionately catastrophic share of morbidity and "
        "mortality. Managing Type 2 Diabetes in elderly patients requires sustained pharmacological compliance, strict dietary modulation, "
        "systematic physical activity, continuous hydration tracking, and diligent dermatological vigilance to preempt irreversible "
        "microvascular and macrovascular complications."
    )
    add_body_p(
        doc,
        "In real-world clinical and domestic environments, successful diabetes self-management is severely undermined by age-related "
        "physiological, cognitive, and sensory declines. Elderly patients frequently experience mild cognitive impairment, executive "
        "dysfunction, short-term memory lapses, visual acuity degradation, and motor tremors. These impairments are compounded by "
        "polypharmacy, where patients are prescribed multi-drug regimens comprising biguanides (Metformin), sulfonylureas (Glimepiride), "
        "DPP-4 inhibitors (Vildagliptin), statins (Atorvastatin), neurotropic vitamins (Methylcobalamin), and subcutaneous basal insulins. "
        "Each pharmaceutical agent possesses distinct administration timings relative to meal intervals, creating intricate daily "
        "schedules that overwhelm senior individuals. Consequently, inadvertent dose omissions, erratic intake timings, and accidental "
        "double-dosing occur frequently, precipitating hazardous episodes of acute hypoglycemia or sustained chronic hyperglycemia."
    )
    add_body_p(
        doc,
        "Simultaneously, chronic hyperglycemia induces diabetic peripheral neuropathy, an insidious microvascular complication that "
        "destroys sensory nerve fibers in the lower extremities. Due to the progressive loss of protective pain and temperature sensation, "
        "elderly patients cannot perceive micro-trauma, blisters, friction burns, or pressure necrosis occurring on the plantar surfaces of "
        "their feet. Concurrently, peripheral arterial disease restricts distal capillary perfusion, while impaired immune phagocytosis "
        "delays tissue repair. As a result, seemingly trivial dermal abrasions rapidly progress into weeping open craters, infected "
        "granulation beds, and necrotic eschar gangrene, clinically diagnosed as Diabetic Foot Ulcers (DFUs). Unrecognized DFUs exhibit a "
        "notorious propensity to escalate into deep-tissue abscesses, osteomyelitis, and systemic sepsis, ultimately necessitating lower-limb "
        "amputation. Clinical epidemiology reveals that every twenty seconds, a lower limb is amputated worldwide due to diabetes complications, "
        "with more than 85% of these amputations being preceded by a preventable, neglected foot ulcer."
    )
    add_body_p(
        doc,
        "CareMate AI is conceived and engineered as an intelligent, unified, adaptive digital healthcare assistant tailored specifically "
        "to the cognitive, visual, and behavioral characteristics of elderly diabetes patients and their families. Rather than serving as "
        "another rigid reminder buzzer, CareMate AI integrates intelligent medication adherence tracking with longitudinal behavioral pattern "
        "learning, multimodal generative clinical guidance, and an on-device computer vision engine for early diabetic foot ulcer screening. "
        "By fusing advanced deep learning architectures with humanized, senior-friendly software ergonomics, the system bridges the critical "
        "chasm between clinical prescriptions and real-world domestic adherence."
    )

    add_h2(doc, "1.1 Objective")
    add_first_p(
        doc,
        "The primary objective of this project is to architect, develop, and empirically evaluate CareMate AI—an end-to-end adaptive "
        "preventive-care and medication adherence ecosystem that empowers senior diabetic patients to maintain rigorous self-care, provides "
        "continuous transparency to designated family caregivers, and enables early, accessible detection of diabetic foot ulcerations using "
        "consumer smartphone cameras."
    )
    add_body_p(doc, "To achieve this comprehensive goal, the specific technical and clinical objectives include:")

    add_bullet_point(doc, "Personalized Geriatric Profile", "To construct a unified digital patient profile capturing clinical demographics, complex multi-drug prescription schedules, meal routines, emergency contacts, and linked caregiver relationships.")
    add_bullet_point(doc, "Intelligent Dual-Modal Reminders", "To deliver context-aware visual and audio medication reminders featuring large touch confirmation targets, high-contrast color palettes, and Web Speech synthesized voice instructions for seniors with visual and motor declines.")
    add_bullet_point(doc, "Behavioral Latency Tracking", "To quantify patient response latencies, measure timestamp deviations between scheduled and confirmed doses, and compute longitudinal adherence analytics including 7-day adherence rates, average delay minutes, and consecutive dose miss streaks.")
    add_bullet_point(doc, "Adaptive Schedule Optimization", "To formulate and implement an adaptive rescheduling engine that dynamically identifies patient behavioral habits (e.g., routine breakfast delays) and shifts future reminder notifications to align with the patient’s natural metabolic rhythm.")
    add_bullet_point(doc, "Computer Vision DFU Screening", "To design and train a custom 4-block deep convolutional neural network (RobustDeepCNN) capable of classifying close-up dermal photographs into normal skin versus abnormal diabetic ulceration with clinical reliability.")
    add_bullet_point(doc, "Skin ROI & Biomarker Isolation", "To engineer a specialized dermatological preprocessing pipeline that performs skin chrominance segmentation in RGB/YCbCr color spaces and quantifies physiological ulcer biomarkers (denuded granulation craters and necrotic eschar), eliminating ambient room and shadow false-positive errors.")
    add_bullet_point(doc, "Multimodal Generative Guidance", "To integrate Google Gemini 1.5 Flash to synthesize patient adherence trends, hydration levels, appointment timelines, and wound screening history into empathetic, daily rotating preventive dietary and foot-care advice.")
    add_bullet_point(doc, "Automated Caregiver Escalation", "To establish an automated alert and priority escalation pipeline that detects repeated non-adherence and abnormal ulcer signs, notifying family caregivers via dedicated dashboards and simulated emergency dispatch.")
    add_bullet_point(doc, "Community Outreach & Navigation", "To integrate a local diabetic health camp locator featuring great-circle proximity calculations and Google Maps Universal Intent navigation for real-time turn-by-turn routing to screening venues.")
    add_bullet_point(doc, "Rigorous Empirical Evaluation", "To validate the system through a comprehensive 5-model deep learning benchmark (comparing RobustDeepCNN against Vision Transformers, VGG19, ResNet50, and MobileNetV2), four-tier quality assurance testing, and real-world field verification.")

    add_h2(doc, "1.2 Motivation")
    add_first_p(
        doc,
        "The motivation behind CareMate AI stems from urgent clinical observations in geriatric endocrinology and health informatics. "
        "Existing mobile health applications intended for chronic disease management overwhelmingly cater to younger, tech-savvy demographics. "
        "These commercial applications feature complex nested navigation menus, diminutive touch targets, low-contrast text fonts, and intrusive "
        "pop-up advertisements that bewilder elderly users. Furthermore, conventional reminder applications operate entirely on rigid, "
        "static chronometric schedules. If an application is configured to issue an alarm at 08:00 AM for Glimepiride (which must be consumed "
        "15 minutes prior to breakfast), but the senior citizen routinely dines at 08:45 AM, the persistent alarm creates severe alarm fatigue. "
        "The senior patient either reflexively dismisses the alarm without consuming the pill or becomes anxious, eventually muting the device "
        "entirely. This phenomenon, known as 'digital alert exhaustion', is a leading cause of mHealth abandonment among elderly demographics."
    )
    add_body_p(
        doc,
        "A second critical motivation arises from the complete fragmentation of existing healthcare tools. In the status quo, an elderly "
        "diabetic patient must utilize one application for setting pill alarms, a secondary logbook for noting water intake, a physical paper "
        "diary for scheduling physician visits, and an entirely separate, expensive hospital appointment for foot ulcer examinations. "
        "Because these disparate streams of health data exist in isolated silos, physicians and family caregivers have no holistic visibility "
        "into the patient’s overall trajectory. A missed dose of Metformin may coincide with acute dehydration and the initial manifestation "
        "of a plantar callus, but because these signals are tracked separately, the looming health crisis remains undetected until hospitalization "
        "becomes inevitable."
    )
    add_body_p(
        doc,
        "Finally, the motivation to incorporate on-device computer vision for diabetic foot ulcer screening is driven by the tragic reality "
        "of diabetic amputations. Senior diabetic patients, often suffering from restricted joint mobility, spinal degeneration, and failing eyesight, "
        "cannot easily bend down to inspect the soles of their feet. Minor abrasions caused by ill-fitting footwear or dry skin fissures go "
        "unnoticed until bacterial colonies colonize the wound bed. Hospital-grade dermatological screening tools and specialized podiatry "
        "clinics are often inaccessible, prohibitively expensive, or located far from rural and suburban households. Developing an accessible, "
        "smartphone-based screening module that empowers the patient or their spouse to snap a photo, receive immediate clinical risk categorization, "
        "and obtain instant navigation to local free health camps provides an indispensable lifeline for limb salvage."
    )

    add_h2(doc, "1.3 Background")
    add_first_p(
        doc,
        "To establish a solid scientific and engineering foundation for CareMate AI, it is necessary to examine the intersecting domains "
        "of geriatric diabetes pharmacology, deep learning in dermatological image analysis, adaptive behavioral reinforcement algorithms, "
        "and multimodal generative artificial intelligence."
    )

    add_h3(doc, "1.3.1 Geriatric Diabetes and Adherence Challenges")
    add_first_p(
        doc,
        "The World Health Organization (WHO) identifies medication adherence as the primary determinant of treatment success in chronic "
        "diseases. In Type 2 Diabetes, adherence is quantitatively defined as the extent to which a patient’s drug-taking behavior corresponds "
        "with agreed recommendations from a healthcare provider. Clinical studies establish that maintaining an adherence rate above 80% is "
        "essential for achieving glycemic stability (Glycated Hemoglobin HbA1c < 7.0%). Among senior adults, however, average adherence rates "
        "frequently plunge below 50%. The pharmacological regimen for elderly diabetic patients typically encompasses oral hypoglycemic "
        "agents with varied mechanisms of action. For example, Biguanides (Metformin) reduce hepatic gluconeogenesis and must be ingested with "
        "meals to prevent gastrointestinal distress; Sulfonylureas (Glimepiride) stimulate pancreatic beta-cell insulin secretion and require "
        "intake exactly before meals to avoid life-threatening hypoglycemia; and DPP-4 inhibitors (Vildagliptin) prolong incretin hormone activity. "
        "When combined with antihypertensive agents and lipid-lowering statins, the complexity of administration schedules induces cognitive "
        "overload. Addressing this requires software that simplifies dose confirmation into intuitive, one-tap actions while actively tracking "
        "behavioral compliance."
    )

    add_h3(doc, "1.3.2 Deep Learning in Diabetic Foot Ulcer Screening")
    add_first_p(
        doc,
        "Convolutional Neural Networks (CNNs) have revolutionized automated computer vision in medical diagnostics. In dermatological "
        "imaging, CNNs utilize hierarchical convolutional kernels to automatically extract spatial features—ranging from low-level edges "
        "and color gradients to high-level biological tissue textures—without requiring manual feature engineering. However, applying deep CNNs "
        "to consumer-captured diabetic foot images introduces significant challenges. Publicly available benchmark datasets, such as the DFU "
        "Challenge dataset, consist predominantly of tightly cropped, high-resolution clinical lesion patches. When a model trained exclusively "
        "on such patches is deployed on a smartphone, real-world user photographs include surrounding room environments, carpet textures, "
        "bedsheets, and pronounced cast shadows. Standard CNN architectures mistake the sharp darkness of a shadow boundary or the red hues of a "
        "bedsheet for open necrotic tissue, generating unacceptably high false-positive rates. Therefore, robust real-world screening requires "
        "coupling deep feature extraction with physiological skin isolation and dermatological biomarker verification."
    )

    add_h3(doc, "1.3.3 Adaptive AI and Behavioral Reinforcement")
    add_first_p(
        doc,
        "Behavioral science demonstrates that human habit formation is fundamentally governed by context and routine. Static reminder "
        "systems fail because they enforce an external chronometric constraint that clashes with human domestic variability. Adaptive reminder "
        "systems, in contrast, treat medication adherence as a dynamic feedback loop. By analyzing time-stamped adherence events over time, "
        "the system models the patient's empirical response latency: the temporal delta between the scheduled dose time and the actual time "
        "of ingestion. Utilizing mathematical smoothing techniques such as Exponential Moving Averages (EMA), the system can detect when a "
        "patient exhibits a consistent latency offset. The software can then automatically suggest or enact an adaptive schedule adjustment, "
        "aligning reminder triggers with the patient's actual domestic lifestyle and dramatically improving long-term adherence sustainability."
    )

    add_h3(doc, "1.3.4 Multimodal Generative AI in Preventive Care")
    add_first_p(
        doc,
        "Recent advances in Large Language Models (LLMs) and multimodal generative AI, such as Google Gemini, offer unprecedented capabilities "
        "for synthesizing heterogeneous medical context into coherent, empathetic natural language. Unlike traditional rule-based expert "
        "systems that emit canned, repetitive strings, generative models can analyze complex multivariate data—including patient age, specific "
        "pharmacological prescriptions, hydration percentages, consecutive missed dose counts, and recent wound screening outcomes—and synthesize "
        "clinically grounded, culturally tailored advice. For elderly patients, the tone of communication is paramount; generative models "
        "can be guided via prompt engineering to communicate with respectful, motivating warmth, delivering actionable dietary choices and "
        "foot-care reminders that rotate dynamically across days and times of day."
    )

    add_h2(doc, "1.4 Problem Statement")
    add_first_p(
        doc,
        "Elderly diabetes patients face severe, interrelated challenges in managing complex multi-drug medication regimens, sustaining "
        "adequate hydration, adhering to doctor follow-up appointments, and detecting early dermatological foot complications before they "
        "deteriorate into limb-threatening ulcers. Conventional mobile health applications exacerbate these difficulties by providing static, "
        "inflexible notifications that induce alert fatigue, presenting cluttered interfaces that confuse senior users, and operating in isolated "
        "functional silos that fail to synthesize behavioral history or provide early vision-based wound screening. Furthermore, existing deep "
        "learning wound classification models suffer from extreme false-positive vulnerability when exposed to uncurated smartphone photographs "
        "containing ambient room shadows and background clutter."
    )
    add_body_p(
        doc,
        "Therefore, there exists a critical research and software engineering need for an integrated, geriatric-accessible, and adaptive "
        "healthcare assistant that: (1) learns individual adherence patterns to dynamically optimize reminder schedules; (2) incorporates a "
        "robust computer vision pipeline that isolates anatomical skin and verifies physiological biomarkers to deliver reliable, shadow-invariant "
        "diabetic wound screening; (3) synthesizes longitudinal health context using multimodal generative intelligence to produce empathetic, "
        "daily rotating preventive guidance; and (4) seamlessly connects elderly patients to designated family caregivers and nearby community "
        "screening camps."
    )

    add_h2(doc, "1.5 Scope of the Project")
    add_first_p(
        doc,
        "The scope of CareMate AI encompasses the end-to-end design, implementation, algorithmic optimization, and empirical evaluation "
        "of a software-based preventive healthcare assistant. The specific functional and technical boundaries include:"
    )

    add_bullet_point(doc, "Target Demographic", "Senior citizens aged 60 and above diagnosed with Type 2 Diabetes Mellitus, along with their family caregivers, sons, daughters, and managing clinicians.")
    add_bullet_point(doc, "Frontend Ecosystem", "A responsive, mobile-first single page application engineered with React 19, TypeScript, and Tailwind CSS, featuring high-contrast typography, large touch targets (min 48px), Web Speech text-to-speech audio readouts, and Web Audio synthesizer chimes.")
    add_bullet_point(doc, "Backend Architecture", "A high-performance asynchronous REST microservice implemented in Python FastAPI with SQLAlchemy ORM and transactional SQLite storage.")
    add_bullet_point(doc, "Deep Learning Vision", "A 4-block custom residual-style CNN (RobustDeepCNN) retrained on 259 clinical DFU and realistic skin images, augmented with skin chrominance segmentation (RGB/YCbCr) and physiological ulcer biomarker heuristics (granulation crater and necrotic eschar quantification).")
    add_bullet_point(doc, "Adaptive Intelligence Engine", "Algorithms calculating adherence latency deltas, consecutive miss streaks, exponential moving averages, and integrating Google Gemini 1.5 Flash for personalized daily guidance.")
    add_bullet_point(doc, "Community Outreach Integration", "A diabetic health camp locator utilizing Haversine distance computations and Google Maps Universal Intent URLs for direct turn-by-turn navigation.")
    add_bullet_point(doc, "Caregiver Support", "A dedicated caregiver dashboard with prescription management, adherence compliance charts, priority alert escalation, and one-tap emergency calling.")

    add_body_p(doc, "Explicit Out-of-Scope Boundaries:")
    add_bullet_point(doc, "Autonomous Medical Diagnosis", "CareMate AI is an assistive decision-support tool. It does not provide definitive medical diagnoses or replace licensed physicians.")
    add_bullet_point(doc, "Automated Drug Prescription", "The system does not autonomously alter drug dosages or prescribe new pharmacological entities; all schedules reflect user-entered doctor prescriptions.")
    add_bullet_point(doc, "Invasive Medical Hardware", "The software does not directly control physical drug delivery pumps or invasive continuous glucose monitors (CGMs).")
    add_bullet_point(doc, "Emergency Critical Care", "The platform is not an intensive care monitor; severe hypoglycemic comas or traumatic injuries require immediate emergency ambulance dispatch.")

print("Chapter 1 module created successfully.")
