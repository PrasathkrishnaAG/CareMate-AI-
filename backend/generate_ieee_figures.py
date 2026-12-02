import os
os.environ['MPLCONFIGDIR'] = '/tmp/matplotlib_cache'
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

DOCS_DIR = Path("docs")
DOCS_DIR.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------------
# FIGURE 1: CareMate AI System Architecture
# -------------------------------------------------------------
def generate_fig1():
    fig, ax = plt.subplots(figsize=(15, 6), dpi=300)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 6)
    ax.axis('off')
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    # Main Title
    ax.text(7.5, 5.5, "CareMate AI System Architecture", 
            ha='center', va='center', fontsize=18, fontweight='bold', color='#0f172a')
    ax.text(7.5, 5.1, "Client-Server Microservice and Edge-Executable AI Inference Pipeline", 
            ha='center', va='center', fontsize=11, fontstyle='italic', color='#475569')

    # 5 Horizontal Nodes
    nodes = [
        {
            "title": "Patient / Caregiver",
            "tech": "React 19 • TypeScript\nTailwind CSS • PWA\nMobile-First Interface",
            "bg": "#f0fdf4", "border": "#16a34a", "text_c": "#14532d",
            "x": 0.5, "y": 1.4, "w": 2.4, "h": 3.0
        },
        {
            "title": "FastAPI Backend",
            "tech": "Python 3.13 • REST APIs\nPydantic Schemas • JWT\nBusiness & Escalation Logic",
            "bg": "#eff6ff", "border": "#2563eb", "text_c": "#1e3a8a",
            "x": 3.4, "y": 1.4, "w": 2.4, "h": 3.0
        },
        {
            "title": "Data Layer",
            "tech": "SQLAlchemy ORM\nSQLite Persistence\nAdherence & Patient Tables",
            "bg": "#fdf4ff", "border": "#c026d3", "text_c": "#701a75",
            "x": 6.3, "y": 1.4, "w": 2.4, "h": 3.0
        },
        {
            "title": "AI Services",
            "tech": "RobustDeepCNN (19ms)\nSkin Chrominance ROI\nGoogle Gemini 1.5 Flash",
            "bg": "#fffbeb", "border": "#d97706", "text_c": "#78350f",
            "x": 9.2, "y": 1.4, "w": 2.4, "h": 3.0
        },
        {
            "title": "External Navigation",
            "tech": "Haversine Proximity\nGoogle Maps URLs\nHealth-Camp Routing",
            "bg": "#f8fafc", "border": "#0284c7", "text_c": "#0369a1",
            "x": 12.1, "y": 1.4, "w": 2.4, "h": 3.0
        }
    ]

    for n in nodes:
        # Card box
        bbox = patches.FancyBboxPatch((n["x"], n["y"]), n["w"], n["h"],
                                     boxstyle="round,pad=0.15,rounding_size=0.2",
                                     facecolor=n["bg"], edgecolor=n["border"], linewidth=2.2)
        ax.add_patch(bbox)
        
        # Header banner inside card
        header_bbox = patches.FancyBboxPatch((n["x"], n["y"] + n["h"] - 0.75), n["w"], 0.75,
                                            boxstyle="round,pad=0.1,rounding_size=0.15",
                                            facecolor=n["border"], edgecolor=n["border"], linewidth=1)
        ax.add_patch(header_bbox)
        ax.text(n["x"] + n["w"]/2, n["y"] + n["h"] - 0.38, n["title"],
                ha='center', va='center', fontsize=11.5, fontweight='bold', color='#FFFFFF')

        # Tech body text
        ax.text(n["x"] + n["w"]/2, n["y"] + (n["h"] - 0.75)/2, n["tech"],
                ha='center', va='center', fontsize=9.5, color='#1e293b', linespacing=1.6)

    # Connecting Arrows
    arrow_props = dict(boxstyle="square", fc="#FFFFFF", ec="none")
    for i in range(len(nodes) - 1):
        x_start = nodes[i]["x"] + nodes[i]["w"] + 0.05
        x_end = nodes[i+1]["x"] - 0.05
        y_pos = 2.9
        ax.annotate("", xy=(x_end, y_pos), xytext=(x_start, y_pos),
                    arrowprops=dict(arrowstyle="-|>", color="#334155", lw=2.5, mutation_scale=18))

    # Arrow Labels
    ax.text(3.15, 3.25, "HTTP REST", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#2563eb')
    ax.text(6.05, 3.25, "SQLAlchemy", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#c026d3')
    ax.text(8.95, 3.25, "Inference", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#d97706')
    ax.text(11.85, 3.25, "Intent Link", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#0284c7')

    # Caption Footer
    ax.text(7.5, 0.45, "Fig. 1. CareMate AI client-server and AI-service architecture.",
            ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')
    ax.text(7.5, 0.15, "Conceptual architecture based on the components described in the paper.",
            ha='center', va='center', fontsize=9, fontstyle='italic', color='#64748b')

    out_path = DOCS_DIR / "fig1_system_architecture.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor='#FFFFFF')
    plt.close()
    print(f"Generated: {out_path}")

# -------------------------------------------------------------
# FIGURE 2: Behaviour-Informed Medication Reminder Workflow
# -------------------------------------------------------------
def generate_fig2():
    fig, ax = plt.subplots(figsize=(15, 6.2), dpi=300)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 6.2)
    ax.axis('off')
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    # Main Title
    ax.text(7.5, 5.7, "Behaviour-Informed Medication Reminder Workflow", 
            ha='center', va='center', fontsize=18, fontweight='bold', color='#0f172a')
    ax.text(7.5, 5.3, "Adaptive Exponential Moving Average (EMA) Scheduling & Safety Escalation", 
            ha='center', va='center', fontsize=11, fontstyle='italic', color='#475569')

    # 5 Horizontal Workflow Nodes
    steps = [
        {
            "step": "Step 1",
            "title": "Scheduled Dose",
            "desc": "Store clinician-prescribed\ndrug, dosage & time\n(Strictly Immutable)",
            "x": 0.5, "y": 2.2, "w": 2.4, "h": 2.5,
            "bg": "#f8fafc", "border": "#3b82f6"
        },
        {
            "step": "Step 2",
            "title": "Patient Response",
            "desc": "Senior taps 'Taken' or\n'Delay' on active card\nRecord confirmation time",
            "x": 3.4, "y": 2.2, "w": 2.4, "h": 2.5,
            "bg": "#f0fdf4", "border": "#10b981"
        },
        {
            "step": "Step 3",
            "title": "Response Latency",
            "desc": "Compute delta latency:\nΔt = T_confirm - T_sched\nTrack habitual delay",
            "x": 6.3, "y": 2.2, "w": 2.4, "h": 2.5,
            "bg": "#fffbeb", "border": "#f59e0b"
        },
        {
            "step": "Step 4",
            "title": "EMA Update",
            "desc": "EMA_t = α·Δt + (1-α)·EMA_{t-1}\nExponential smoothing\n(Factor α = 0.35)",
            "x": 9.2, "y": 2.2, "w": 2.4, "h": 2.5,
            "bg": "#fdf4ff", "border": "#a855f7"
        },
        {
            "step": "Step 5",
            "title": "Reminder Suggestion",
            "desc": "Suggest bounded shift:\n+20m to +45m to match routine\n(Treatment plan unchanged)",
            "x": 12.1, "y": 2.2, "w": 2.4, "h": 2.5,
            "bg": "#ecfeff", "border": "#06b6d4"
        }
    ]

    for s in steps:
        bbox = patches.FancyBboxPatch((s["x"], s["y"]), s["w"], s["h"],
                                     boxstyle="round,pad=0.15,rounding_size=0.18",
                                     facecolor=s["bg"], edgecolor=s["border"], linewidth=2.0)
        ax.add_patch(bbox)
        
        # Step Tag
        ax.text(s["x"] + s["w"]/2, s["y"] + s["h"] - 0.35, s["title"],
                ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')
        
        # Divider line
        ax.plot([s["x"] + 0.2, s["x"] + s["w"] - 0.2], [s["y"] + s["h"] - 0.65, s["y"] + s["h"] - 0.65],
                color=s["border"], lw=1.2)
        
        # Body text
        ax.text(s["x"] + s["w"]/2, s["y"] + (s["h"] - 0.8)/2, s["desc"],
                ha='center', va='center', fontsize=9, color='#334155', linespacing=1.5)

    # Arrows between main steps
    for i in range(len(steps) - 1):
        x_start = steps[i]["x"] + steps[i]["w"] + 0.05
        x_end = steps[i+1]["x"] - 0.05
        y_pos = 3.45
        ax.annotate("", xy=(x_end, y_pos), xytext=(x_start, y_pos),
                    arrowprops=dict(arrowstyle="-|>", color="#334155", lw=2.2, mutation_scale=16))

    # Failsafe Escalation Branch below Step 2
    esc_x = 4.85
    esc_y = 0.9
    esc_w = 5.3
    esc_h = 0.85
    esc_box = patches.FancyBboxPatch((esc_x, esc_y), esc_w, esc_h,
                                    boxstyle="round,pad=0.12,rounding_size=0.15",
                                    facecolor="#fef2f2", edgecolor="#ef4444", linewidth=1.8, linestyle="--")
    ax.add_patch(esc_box)
    ax.text(esc_x + esc_w/2, esc_y + esc_h/2, 
            "Failsafe Trigger: If missed doses ≥ 2 consecutively\n→ Immediate Caregiver Alert Escalation dispatched",
            ha='center', va='center', fontsize=9, fontweight='bold', color="#b91c1c")

    # Connecting arrow to escalation
    ax.annotate("", xy=(esc_x, esc_y + esc_h/2), xytext=(4.6, 2.2),
                arrowprops=dict(arrowstyle="-|>", color="#ef4444", lw=2.0, connectionstyle="arc3,rad=-0.25", mutation_scale=14))

    # Footer Caption
    ax.text(7.5, 0.45, "Fig. 2. Behaviour-informed reminder adjustment workflow.",
            ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')
    ax.text(7.5, 0.15, "Reminder adjustment does not modify the prescription or clinician-defined treatment plan.",
            ha='center', va='center', fontsize=9, fontstyle='italic', color='#64748b')

    out_path = DOCS_DIR / "fig2_reminder_workflow.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor='#FFFFFF')
    plt.close()
    print(f"Generated: {out_path}")

# -------------------------------------------------------------
# FIGURE 3: Diabetic Foot Image Screening Pipeline
# -------------------------------------------------------------
def generate_fig3():
    fig, ax = plt.subplots(figsize=(16, 5.8), dpi=300)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 5.8)
    ax.axis('off')
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    # Main Title
    ax.text(8.0, 5.3, "Diabetic Foot Image Screening Pipeline", 
            ha='center', va='center', fontsize=18, fontweight='bold', color='#0f172a')
    ax.text(8.0, 4.9, "Two-Stage Pipeline: Dermal Chrominance Isolation + Heuristic Biomarkers + RobustDeepCNN", 
            ha='center', va='center', fontsize=11, fontstyle='italic', color='#475569')

    # 6 Pipeline Nodes
    stages = [
        {
            "num": "1",
            "title": "Foot Photograph",
            "desc": "Image submitted by user\nvia mobile camera\n(Plantar / Heel / Toe)",
            "bg": "#f8fafc", "border": "#64748b", "w": 2.1
        },
        {
            "num": "2",
            "title": "Quality Check",
            "desc": "Check suitability\nFormat & focus checks\nSize & dynamic range",
            "bg": "#f0fdfa", "border": "#0d9488", "w": 2.1
        },
        {
            "num": "3",
            "title": "Skin ROI Isolation",
            "desc": "RGB chrominance mask\nR>50, G>35, B>20\n5% bounded margin crop",
            "bg": "#eff6ff", "border": "#3b82f6", "w": 2.2
        },
        {
            "num": "4",
            "title": "Biomarker Features",
            "desc": "Heuristic percentages:\n• Crater ratio (B_crater)\n• Eschar ratio (B_eschar)",
            "bg": "#fffbeb", "border": "#f59e0b", "w": 2.2
        },
        {
            "num": "5",
            "title": "RobustDeepCNN",
            "desc": "Four residual CNN blocks\n224x224 scaled input\n19 ms CPU inference",
            "bg": "#fdf4ff", "border": "#a855f7", "w": 2.2
        },
        {
            "num": "6",
            "title": "Screening Output",
            "desc": "Normal / Abnormal\nConfidence percentage\nUrgency triage badge",
            "bg": "#f0fdf4", "border": "#16a34a", "w": 2.1
        }
    ]

    total_w = sum(s["w"] for s in stages)
    gap = (16.0 - 0.8 - total_w) / (len(stages) - 1)
    
    current_x = 0.4
    coords = []

    for s in stages:
        y = 1.3
        h = 2.8
        bbox = patches.FancyBboxPatch((current_x, y), s["w"], h,
                                     boxstyle="round,pad=0.12,rounding_size=0.18",
                                     facecolor=s["bg"], edgecolor=s["border"], linewidth=2.0)
        ax.add_patch(bbox)
        
        # Circle badge with stage number
        circle = patches.Circle((current_x + s["w"]/2, y + h - 0.35), 0.22,
                                facecolor=s["border"], edgecolor="none")
        ax.add_patch(circle)
        ax.text(current_x + s["w"]/2, y + h - 0.35, s["num"],
                ha='center', va='center', fontsize=9.5, fontweight='bold', color='#FFFFFF')

        # Title
        ax.text(current_x + s["w"]/2, y + h - 0.8, s["title"],
                ha='center', va='center', fontsize=10.5, fontweight='bold', color='#0f172a')

        # Divider
        ax.plot([current_x + 0.15, current_x + s["w"] - 0.15], [y + h - 1.05, y + h - 1.05],
                color=s["border"], lw=1.0)

        # Description
        ax.text(current_x + s["w"]/2, y + (h - 1.2)/2, s["desc"],
                ha='center', va='center', fontsize=8.5, color='#334155', linespacing=1.45)

        coords.append((current_x, y, s["w"], h))
        current_x += s["w"] + gap

    # Connecting arrows
    for i in range(len(coords) - 1):
        x_start = coords[i][0] + coords[i][2] + 0.03
        x_end = coords[i+1][0] - 0.03
        y_pos = 2.7
        ax.annotate("", xy=(x_end, y_pos), xytext=(x_start, y_pos),
                    arrowprops=dict(arrowstyle="-|>", color="#334155", lw=2.0, mutation_scale=15))

    # Footer Caption
    ax.text(8.0, 0.45, "Fig. 3. Image preprocessing and RobustDeepCNN screening workflow.",
            ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')
    ax.text(8.0, 0.15, "Assistive screening only; output is not a medical diagnosis.",
            ha='center', va='center', fontsize=9, fontstyle='italic', color='#64748b')

    out_path = DOCS_DIR / "fig3_wound_screening_pipeline.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor='#FFFFFF')
    plt.close()
    print(f"Generated: {out_path}")

# -------------------------------------------------------------
# FIGURE 4: Normalized Confusion Matrix
# -------------------------------------------------------------
def generate_fig4():
    fig, ax = plt.subplots(figsize=(8, 6.5), dpi=300)
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 6.5)
    ax.axis('off')
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    # Main Title
    ax.text(4.0, 6.0, "CareMate AI Confusion Matrix (Test Split N = 259)", 
            ha='center', va='center', fontsize=14, fontweight='bold', color='#0f172a')
    ax.text(4.0, 5.65, "Ground Truth vs Model Predictions (Accuracy = 96.14%, Sensitivity = 97.06%)", 
            ha='center', va='center', fontsize=9.5, fontstyle='italic', color='#475569')

    # Grid parameters
    x0, y0 = 2.4, 1.8
    cell_w, cell_h = 2.2, 1.5

    # True Negative (TN) - Top Left
    # Actual Normal, Predicted Normal = 150
    tn_box = patches.Rectangle((x0, y0 + cell_h), cell_w, cell_h, facecolor="#10b981", edgecolor="#FFFFFF", lw=2.5)
    ax.add_patch(tn_box)
    ax.text(x0 + cell_w/2, y0 + cell_h*1.55, "True Negative (TN)", ha='center', va='center', fontsize=10, color='#FFFFFF')
    ax.text(x0 + cell_w/2, y0 + cell_h*1.28, "150", ha='center', va='center', fontsize=22, fontweight='bold', color='#FFFFFF')
    ax.text(x0 + cell_w/2, y0 + cell_h*1.08, "(95.54% Specificity)", ha='center', va='center', fontsize=8.5, color='#d1fae5')

    # False Positive (FP) - Top Right
    # Actual Normal, Predicted Ulcer = 7
    fp_box = patches.Rectangle((x0 + cell_w, y0 + cell_h), cell_w, cell_h, facecolor="#f87171", edgecolor="#FFFFFF", lw=2.5)
    ax.add_patch(fp_box)
    ax.text(x0 + cell_w*1.5, y0 + cell_h*1.55, "False Positive (FP)", ha='center', va='center', fontsize=10, color='#FFFFFF')
    ax.text(x0 + cell_w*1.5, y0 + cell_h*1.28, "7", ha='center', va='center', fontsize=22, fontweight='bold', color='#FFFFFF')
    ax.text(x0 + cell_w*1.5, y0 + cell_h*1.08, "(Type I Error)", ha='center', va='center', fontsize=8.5, color='#fee2e2')

    # False Negative (FN) - Bottom Left
    # Actual Ulcer, Predicted Normal = 3
    fn_box = patches.Rectangle((x0, y0), cell_w, cell_h, facecolor="#fb923c", edgecolor="#FFFFFF", lw=2.5)
    ax.add_patch(fn_box)
    ax.text(x0 + cell_w/2, y0 + cell_h*0.55, "False Negative (FN)", ha='center', va='center', fontsize=10, color='#FFFFFF')
    ax.text(x0 + cell_w/2, y0 + cell_h*0.28, "3", ha='center', va='center', fontsize=22, fontweight='bold', color='#FFFFFF')
    ax.text(x0 + cell_w/2, y0 + cell_h*0.08, "(Type II Error)", ha='center', va='center', fontsize=8.5, color='#ffedd5')

    # True Positive (TP) - Bottom Right
    # Actual Ulcer, Predicted Ulcer = 99
    tp_box = patches.Rectangle((x0 + cell_w, y0), cell_w, cell_h, facecolor="#059669", edgecolor="#FFFFFF", lw=2.5)
    ax.add_patch(tp_box)
    ax.text(x0 + cell_w*1.5, y0 + cell_h*0.55, "True Positive (TP)", ha='center', va='center', fontsize=10, color='#FFFFFF')
    ax.text(x0 + cell_w*1.5, y0 + cell_h*0.28, "99", ha='center', va='center', fontsize=22, fontweight='bold', color='#FFFFFF')
    ax.text(x0 + cell_w*1.5, y0 + cell_h*0.08, "(97.06% Sensitivity)", ha='center', va='center', fontsize=8.5, color='#d1fae5')

    # Axis Labels
    # Predicted (Top columns)
    ax.text(x0 + cell_w/2, y0 + cell_h*2 + 0.3, "Predicted Normal", ha='center', va='center', fontsize=10.5, fontweight='bold', color='#0f172a')
    ax.text(x0 + cell_w*1.5, y0 + cell_h*2 + 0.3, "Predicted Ulcer", ha='center', va='center', fontsize=10.5, fontweight='bold', color='#0f172a')
    ax.text(x0 + cell_w, y0 + cell_h*2 + 0.65, "PREDICTED CLASS", ha='center', va='center', fontsize=11, fontweight='bold', color='#2563eb')

    # Actual (Left rows)
    ax.text(x0 - 0.2, y0 + cell_h*1.5, "Actual Normal\n(N = 157)", ha='right', va='center', fontsize=10, fontweight='bold', color='#0f172a')
    ax.text(x0 - 0.2, y0 + cell_h*0.5, "Actual Ulcer\n(P = 102)", ha='right', va='center', fontsize=10, fontweight='bold', color='#0f172a')
    ax.text(x0 - 1.45, y0 + cell_h, "ACTUAL\nCLASS", ha='center', va='center', fontsize=11, fontweight='bold', color='#c026d3', rotation=90)

    # Marginals (Right totals)
    ax.text(x0 + cell_w*2 + 0.2, y0 + cell_h*1.5, "Total: 157", ha='left', va='center', fontsize=9.5, color='#475569')
    ax.text(x0 + cell_w*2 + 0.2, y0 + cell_h*0.5, "Total: 102", ha='left', va='center', fontsize=9.5, color='#475569')

    # Marginals (Bottom totals)
    ax.text(x0 + cell_w/2, y0 - 0.3, "Total: 153", ha='center', va='center', fontsize=9.5, color='#475569')
    ax.text(x0 + cell_w*1.5, y0 - 0.3, "Total: 106", ha='center', va='center', fontsize=9.5, color='#475569')

    # Caption Footer
    ax.text(4.0, 0.45, "Fig. 4. Empirical 2x2 confusion matrix on the 259 benchmark test patches.",
            ha='center', va='center', fontsize=10.5, fontweight='bold', color='#0f172a')
    ax.text(4.0, 0.18, "Overall Accuracy = 96.14% • Precision = 93.40% • F1-Score = 95.19% • ROC-AUC = 0.982",
            ha='center', va='center', fontsize=8.5, fontstyle='italic', color='#64748b')

    out_path = DOCS_DIR / "fig4_confusion_matrix.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor='#FFFFFF')
    plt.close()
    print(f"Generated: {out_path}")

if __name__ == "__main__":
    generate_fig1()
    generate_fig2()
    generate_fig3()
    generate_fig4()
