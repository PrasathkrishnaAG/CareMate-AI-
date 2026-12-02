"""
Generate a professional, high-resolution Testing Pyramid Hierarchy diagram for CareMate AI
Saved to docs/testing_pyramid.png for embedding into Word and PDF documents.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_IMAGE = PROJECT_ROOT / "docs" / "testing_pyramid.png"

def create_pyramid():
    fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # Background canvas
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    # Title Banner
    ax.text(5.0, 6.6, "TESTING PYRAMID HIERARCHY", 
            ha='center', va='center', fontsize=14, fontweight='bold', 
            color='#003366', fontfamily='sans-serif',
            bbox=dict(boxstyle='square,pad=0.4', facecolor='#EBF3FA', edgecolor='#003366', linewidth=1.5))

    # Pyramid Dimensions
    # 4 Tiers: from bottom y=0.8 to top y=5.8
    # Tier 1 (Base): y from 0.8 to 2.0
    # Tier 2: y from 2.05 to 3.25
    # Tier 3: y from 3.30 to 4.50
    # Tier 4 (Apex): y from 4.55 to 5.80

    # Center is at x = 2.7
    cx = 2.7

    # Layer 1: Unit Testing (Base)
    # Bottom width: 4.8 (x from 0.3 to 5.1), Top width: 3.8 (x from 0.8 to 4.6)
    p1 = patches.Polygon([[0.3, 0.8], [5.1, 0.8], [4.5, 2.0], [0.9, 2.0]], 
                         closed=True, facecolor='#1B365D', edgecolor='#FFFFFF', linewidth=2)
    ax.add_patch(p1)
    ax.text(cx, 1.4, "UNIT TESTING\n(Base Layer)", ha='center', va='center', 
            color='#FFFFFF', fontsize=10.5, fontweight='bold')

    # Layer 2: Model Metrics Validation
    # Bottom: 3.7 (x from 0.85 to 4.55), Top: 2.7 (x from 1.35 to 4.05)
    p2 = patches.Polygon([[0.95, 2.05], [4.45, 2.05], [3.9, 3.25], [1.5, 3.25]], 
                         closed=True, facecolor='#006699', edgecolor='#FFFFFF', linewidth=2)
    ax.add_patch(p2)
    ax.text(cx, 2.65, "MODEL BENCHMARKING\n& ML METRICS", ha='center', va='center', 
            color='#FFFFFF', fontsize=10, fontweight='bold')

    # Layer 3: Integration Testing
    # Bottom: 2.6 (x from 1.4 to 4.0), Top: 1.6 (x from 1.9 to 3.5)
    p3 = patches.Polygon([[1.55, 3.30], [3.85, 3.30], [3.35, 4.50], [2.05, 4.50]], 
                         closed=True, facecolor='#008080', edgecolor='#FFFFFF', linewidth=2)
    ax.add_patch(p3)
    ax.text(cx, 3.9, "INTEGRATION\nTESTING", ha='center', va='center', 
            color='#FFFFFF', fontsize=10, fontweight='bold')

    # Layer 4: UAT (Apex)
    # Bottom: 1.5 (x from 1.95 to 3.45), Top: apex at (2.7, 5.8)
    p4 = patches.Polygon([[2.10, 4.55], [3.30, 4.55], [2.7, 5.80]], 
                         closed=True, facecolor='#E06A3B', edgecolor='#FFFFFF', linewidth=2)
    ax.add_patch(p4)
    ax.text(cx, 4.95, "UAT\n& E2E", ha='center', va='center', 
            color='#FFFFFF', fontsize=9.5, fontweight='bold')

    # Right side: Detail cards aligned with each tier
    card_x = 5.6
    card_w = 4.1

    # Tier 4 Card
    box4 = patches.FancyBboxPatch((card_x, 4.6), card_w, 1.15,
                                  boxstyle="round,pad=0.15", facecolor='#FDF6F0', 
                                  edgecolor='#E06A3B', linewidth=1.5)
    ax.add_patch(box4)
    ax.text(card_x + 0.15, 5.45, "User Acceptance & Mobile Verification (Real Devices)", 
            fontsize=9.5, fontweight='bold', color='#B84518')
    ax.text(card_x + 0.15, 5.15, "• Tested on iPhone Safari & Mac Chrome simultaneously\n• Verified Web Audio Synthesizer alarms on appointment booking\n• Validated senior accessibility: large touch zones (>48px)", 
            fontsize=8, color='#333333', va='top')
    # Connecting dashed line
    ax.plot([3.15, card_x], [5.15, 5.15], color='#E06A3B', linestyle='--', linewidth=1.5)

    # Tier 3 Card
    box3 = patches.FancyBboxPatch((card_x, 3.35), card_w, 1.15,
                                  boxstyle="round,pad=0.15", facecolor='#F0F9F9', 
                                  edgecolor='#008080', linewidth=1.5)
    ax.add_patch(box3)
    ax.text(card_x + 0.15, 4.20, "API Integration Testing (FastAPI TestClient)", 
            fontsize=9.5, fontweight='bold', color='#006666')
    ax.text(card_x + 0.15, 3.90, "• Complete REST API route testing with HTTP response 200 OK\n• SQLite foreign key cascades: Patients → Appointments / Alerts\n• Reverse proxy forwarding: Vite Port 5173 → FastAPI Port 8000", 
            fontsize=8, color='#333333', va='top')
    ax.plot([3.6, card_x], [3.9, 3.9], color='#008080', linestyle='--', linewidth=1.5)

    # Tier 2 Card
    box2 = patches.FancyBboxPatch((card_x, 2.1), card_w, 1.15,
                                  boxstyle="round,pad=0.15", facecolor='#F0F7FB', 
                                  edgecolor='#006699', linewidth=1.5)
    ax.add_patch(box2)
    ax.text(card_x + 0.15, 2.95, "Machine Learning Performance Validation", 
            fontsize=9.5, fontweight='bold', color='#004C73')
    ax.text(card_x + 0.15, 2.65, "• DFU benchmark test evaluation on 259 independent patches\n• 96.14% Test Accuracy, 97.06% Ulcer Recall, 95.19% F1-Score\n• Validated 0% false positives on real user hand/leg uploads", 
            fontsize=8, color='#333333', va='top')
    ax.plot([4.2, card_x], [2.65, 2.65], color='#006699', linestyle='--', linewidth=1.5)

    # Tier 1 Card
    box1 = patches.FancyBboxPatch((card_x, 0.85), card_w, 1.15,
                                  boxstyle="round,pad=0.15", facecolor='#F4F6F9', 
                                  edgecolor='#1B365D', linewidth=1.5)
    ax.add_patch(box1)
    ax.text(card_x + 0.15, 1.70, "Component Unit Verification", 
            fontsize=9.5, fontweight='bold', color='#1B365D')
    ax.text(card_x + 0.15, 1.40, "• Skin chrominance segmentation: R>50, G>35, B>20, R>G>B\n• Necrotic eschar (R,G,B<35) and raw crater (R-G>55) ratio checks\n• Delta latency computation: scheduledTime vs actual confirmation", 
            fontsize=8, color='#333333', va='top')
    ax.plot([4.8, card_x], [1.4, 1.4], color='#1B365D', linestyle='--', linewidth=1.5)

    # Footer note
    ax.text(5.0, 0.25, "Fig. 11.1: Four-Tier Testing Pyramid Hierarchy & Quality Assurance Framework for CareMate AI", 
            ha='center', va='center', fontsize=9.5, fontstyle='italic', color='#555555')

    plt.tight_layout()
    plt.savefig(str(OUTPUT_IMAGE), dpi=300, bbox_inches='tight', facecolor='#FFFFFF')
    plt.close()
    print(f"Generated Testing Pyramid Diagram: {OUTPUT_IMAGE}")

if __name__ == "__main__":
    create_pyramid()
