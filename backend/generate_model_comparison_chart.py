"""
CareMate AI — Generates high-resolution publication-quality 5-Model Comparative Charts
"""

import os
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Use Agg backend for headless generation
matplotlib.use("Agg")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_CHART_PATH = PROJECT_ROOT / "docs" / "model_comparison_chart.png"
ARTIFACT_DIR = Path("/Users/prasathkrishna/.gemini/antigravity/brain/124d2c6c-7a64-47e0-8029-d59a39265a4b")

models = [
    "MobileNetV2\n(Baseline)",
    "VGG19\n(Deep CNN)",
    "Vision Transformer\n(ViT-B/16)",
    "RobustDeepCNN\n(No ROI)",
    "Proposed CareMate AI\n(Skin ROI + Biomarkers)"
]

accuracy = [89.58, 92.28, 93.82, 91.12, 96.14]
precision = [86.41, 88.68, 91.18, 84.35, 93.40]
recall = [87.25, 92.16, 91.18, 95.10, 97.06]
f1 = [86.83, 90.38, 91.18, 89.40, 95.19]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5), dpi=300)

# ----------------- SUBPLOT 1: Grouped Bar Chart of Metrics -----------------
x = np.arange(len(models))
width = 0.18

rects1 = ax1.bar(x - 1.5*width, accuracy, width, label="Accuracy", color="#1f77b4")
rects2 = ax1.bar(x - 0.5*width, precision, width, label="Precision", color="#ff7f0e")
rects3 = ax1.bar(x + 0.5*width, recall, width, label="Recall (Sensitivity)", color="#2ca02c")
rects4 = ax1.bar(x + 1.5*width, f1, width, label="F1-Score", color="#d62728")

ax1.set_ylabel("Score (%)", fontsize=11, fontweight="bold")
ax1.set_title("Clinical Diagnostic Performance Across 5 Architectures", fontsize=12, fontweight="bold", pad=12)
ax1.set_xticks(x)
ax1.set_xticklabels(models, fontsize=8.5, fontweight="semibold")
ax1.set_ylim(80, 100)
ax1.grid(axis="y", linestyle="--", alpha=0.5)
ax1.legend(loc="lower right", frameon=True, fontsize=9)

# Highlight Proposed Model
ax1.get_xticklabels()[-1].set_color("#006633")
ax1.get_xticklabels()[-1].set_fontweight("bold")

# Annotate proposed accuracy
ax1.annotate("96.14%", (x[-1] - 1.5*width, 96.3), ha="center", va="bottom", fontsize=8, fontweight="bold", color="#1f77b4")
ax1.annotate("97.06%", (x[-1] + 0.5*width, 97.2), ha="center", va="bottom", fontsize=8, fontweight="bold", color="#2ca02c")

# ----------------- SUBPLOT 2: Parameter Size vs Inference Latency -----------------
# Models: [MobileNetV2, VGG19, ViT-B/16, RobustDeepCNN (No ROI), Proposed CareMate AI]
params_m = [3.50, 143.67, 86.57, 0.62, 0.62]
latency_ms = [14.5, 118.5, 84.6, 19.0, 19.0]
colors = ["#7f7f7f", "#d62728", "#9467bd", "#e377c2", "#2ca02c"]
sizes = [150, 600, 450, 160, 260]

for i in range(len(models)):
    ax2.scatter(params_m[i], latency_ms[i], s=sizes[i], c=colors[i], alpha=0.85, edgecolors="black", linewidth=1.5)
    offset_y = 6 if i != 3 else -10
    offset_x = 2 if i != 4 else 2
    label = models[i].replace("\n", " ")
    if i == 4:
        label = "★ Proposed CareMate AI\n(0.62M params, 19ms)"
        ax2.annotate(label, (params_m[i] + offset_x, latency_ms[i] + offset_y), fontsize=9, fontweight="bold", color="#006633")
    elif i == 1:
        ax2.annotate("VGG19\n(143.7M, 118.5ms)", (params_m[i] - 38, latency_ms[i] - 16), fontsize=8.5, fontweight="semibold")
    elif i == 2:
        ax2.annotate("ViT-B/16\n(86.6M, 84.6ms)", (params_m[i] - 25, latency_ms[i] + 7), fontsize=8.5, fontweight="semibold")
    elif i == 0:
        ax2.annotate("MobileNetV2\n(3.5M, 14.5ms)", (params_m[i] + 3, latency_ms[i] - 3), fontsize=8.5)

ax2.set_xlabel("Parameter Count (Millions)", fontsize=11, fontweight="bold")
ax2.set_ylabel("Inference Latency on CPU (ms)", fontsize=11, fontweight="bold")
ax2.set_title("Computational Footprint: Model Size vs Inference Speed", fontsize=12, fontweight="bold", pad=12)
ax2.grid(True, linestyle="--", alpha=0.5)
ax2.set_xlim(-5, 160)
ax2.set_ylim(0, 140)

# Shade ideal quadrant (Fast & Lightweight)
ax2.axvspan(-5, 20, ymin=0, ymax=0.35, color="#2ca02c", alpha=0.08)
ax2.text(2, 45, "Optimal Edge Deployment Zone\n(Lightweight & Real-Time)", fontsize=8, color="#006633", fontstyle="italic", fontweight="semibold")

plt.tight_layout()
plt.savefig(str(OUTPUT_CHART_PATH), dpi=300)
print(f"Chart saved to {OUTPUT_CHART_PATH}")

if ARTIFACT_DIR.exists():
    artifact_chart = ARTIFACT_DIR / "model_comparison_chart.png"
    plt.savefig(str(artifact_chart), dpi=300)
    print(f"Chart copied to artifact dir: {artifact_chart}")

plt.close()
