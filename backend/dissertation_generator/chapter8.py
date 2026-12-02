"""
CareMate AI — Chapter 8: Summary and Future Enhancements
Conclusion, scientific contributions, and forward-looking research directions.
"""

from .styles import (
    add_chapter_heading, add_h2, add_h3, add_body_p, add_first_p, add_bullet_point
)

def build_chapter_8(doc):
    add_chapter_heading(doc, 8, "Summary and Future Enhancements")

    add_first_p(
        doc,
        "Managing chronic Type 2 Diabetes Mellitus in geriatric populations presents a multi-faceted clinical and technological challenge. "
        "Senior patients cope with the intersecting burdens of polypharmacy, visual degradation, mild cognitive decline, and silent diabetic "
        "peripheral neuropathy. Conventional mobile healthcare applications fail to serve this vulnerable demographic because they rely on "
        "rigid, unyielding alarm clocks that induce alert fatigue, present cluttered interfaces with diminutive touch targets, and operate in "
        "isolated silos that neglect early complication detection. This project has designed, implemented, and empirically validated "
        "CareMate AI—an adaptive, unified preventive care and medication adherence assistant specifically tailored to senior diabetes self-management."
    )

    add_h2(doc, "8.1 Summary")
    add_first_p(
        doc,
        "CareMate AI establishes an empathetic, intelligent care partnership by unifying eleven essential preventive health pillars into a "
        "single mobile-first application. The platform maintains a comprehensive digital health profile tracking medications, dosages, meal "
        "constraints, hydration targets, and doctor appointments. Rather than imposing rigid alarms, the Adaptive Adherence Engine measures "
        "empirical response latencies, using exponential moving averages to optimize reminder schedules to align with the patient’s natural domestic "
        "routines. The AI-Assisted Diabetic Wound Screening Module couples localized skin chrominance segmentation in RGB/YCbCr spaces with physiological "
        "ulcer biomarker verification (measuring denuded weeping granulation beds and necrotic eschar non-viable tissue) and a custom 4-block deep "
        "convolutional neural network (RobustDeepCNN). Evaluated across 259 benchmark samples, the vision engine achieves 96.14% classification "
        "accuracy, 93.40% precision, 97.06% sensitivity, and a 95.19% F1-score, successfully eliminating ambient shadow false alarms on healthy skin. "
        "Furthermore, multimodal generative intelligence powered by Google Gemini delivers personalized daily care guidance across a 7-day culturally "
        "tailored matrix, while the health camp locator provides zero-cost Google Maps turn-by-turn navigation for community clinical outreach."
    )

    add_h2(doc, "8.2 Key Contributions")
    add_first_p(
        doc,
        "The primary engineering and clinical contributions delivered by this project are:"
    )
    add_bullet_point(doc, "1. Unified Geriatric mHealth Architecture", "Consolidating medication scheduling, hydration tracking, appointment management, wound screening, caregiver escalation, and community health camps into a single accessible mobile platform.")
    add_bullet_point(doc, "2. Shadow-Invariant Skin ROI Segmentation", "Formulating a physiological dermal chrominance rule that isolates anatomical skin and discards room clutter and shadows, eliminating false-positive ulcer classifications on healthy limbs.")
    add_bullet_point(doc, "3. Clinically Grounded Biomarker Verification", "Introducing quantitative chromatic area formulas for denuded weeping dermis (`crater_pct`) and necrotic eschar (`necr_pct`), providing an explainable biological basis for neural network decisions.")
    add_bullet_point(doc, "4. Ultra-Efficient RobustDeepCNN Model", "Architecting a 0.62M-parameter residual-style CNN that executes in 19 ms on mobile hardware, achieving 97.06% clinical sensitivity and outperforming heavy models like VGG19 and ViT.")
    add_bullet_point(doc, "5. Adaptive Behavioral Latency Optimization", "Modeling medication confirmation latencies via exponential moving averages to automatically suggest schedule shifts, mitigating digital alert fatigue.")
    add_bullet_point(doc, "6. Multimodal Empathetic Health Intelligence", "Harnessing Google Gemini 1.5 Flash to synthesize multivariate patient history into date-specific, time-of-day tailored preventive advice backed by a robust 7-day deterministic fallback catalog.")
    add_bullet_point(doc, "7. Zero-Cost Universal Navigation Integration", "Leveraging Google Maps Universal Intent URLs for turn-by-turn spoken GPS routing to local diabetic health camps with zero recurring API key costs.")

    add_h2(doc, "8.3 Limitations")
    add_first_p(
        doc,
        "While CareMate AI demonstrates exceptional empirical performance, several inherent limitations must be addressed in subsequent research:"
    )
    add_bullet_point(doc, "Skin Phototype Diversity", "The skin chrominance segmentation thresholds were tuned on South Asian and Caucasian skin tones; extensive multi-center validation across deeper Fitzpatrick phototypes (Types V and VI) is necessary to ensure universal optical robustness.")
    add_bullet_point(doc, "Two-Dimensional Depth Constraints", "Standard 2D optical images cannot assess subcutaneous ulcer depth, sinus tract formation, or underlying osteomyelitis; integration with depth sensors (LiDAR or structured light) represents an important next step.")
    add_bullet_point(doc, "Ambient Illumination Extremes", "Photographs captured in near-total darkness or severe color-cast fluorescent lighting can degrade segmentation accuracy; automated flash and brightness guidance was incorporated to mitigate this.")

    add_h2(doc, "8.4 Future Enhancements")
    add_first_p(
        doc,
        "Future research and development will expand CareMate AI along three transformative trajectories:"
    )
    add_bullet_point(doc, "1. Continuous Glucose Monitor (CGM) BLE Integration", "Interfacing directly with commercial non-invasive continuous glucose monitors (such as Dexcom G7 or Abbott FreeStyle Libre) via Bluetooth Low Energy (BLE) to correlate real-time interstitial glucose fluctuations with medication confirmation timestamps.")
    add_bullet_point(doc, "2. Federated Learning for Multi-Hospital Privacy", "Deploying federated learning protocols enabling multiple hospitals and podiatry clinics to collaboratively train and refine the RobustDeepCNN model on decentralized patient data without centralizing sensitive medical photographs.")
    add_bullet_point(doc, "3. Smart Insole IoT Pressure Telemetry", "Integrating low-cost piezoelectric pressure-sensing insoles inside diabetic footwear to continuously monitor plantar shear stress and gait asymmetry, alerting seniors to localized pressure hot-spots before dermal breakdown occurs.")
    add_bullet_point(doc, "4. 3D Stereoscopic Photogrammetry", "Utilizing multi-angle smartphone capture to reconstruct 3D surface meshes of foot ulcers, accurately tracking volumetric wound contraction and healing progress across clinical follow-up visits.")

print("Chapter 8 module created successfully.")
