"""
CareMate AI — Master Final Dissertation Builder
Executes modular chapter assembly to produce the complete publication-grade Word (.docx)
and Markdown (.md) dissertation report adhering to VIT SWE3004 specifications.
"""

import os
import shutil
import sys
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Ensure dissertation_generator package is on python path
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))

from dissertation_generator.preliminary import (
    add_cover_page, add_declaration_page, add_certificate_page,
    add_acknowledgement_page, add_executive_summary_page,
    add_table_of_contents, add_list_of_figures, add_list_of_tables,
    add_abbreviations_and_symbols
)
from dissertation_generator.chapter1 import build_chapter_1
from dissertation_generator.chapter2 import build_chapter_2
from dissertation_generator.chapter3 import build_chapter_3
from dissertation_generator.chapter4 import build_chapter_4
from dissertation_generator.chapter5 import build_chapter_5
from dissertation_generator.chapter6 import build_chapter_6
from dissertation_generator.chapter7 import build_chapter_7
from dissertation_generator.chapter8 import build_chapter_8
from dissertation_generator.references_appendices import build_references_and_appendices

DOCS_DIR = PROJECT_ROOT / "docs"
DOCS_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_DOCX_PATH = DOCS_DIR / "CareMate_AI_Final_Dissertation_Report.docx"
ROOT_DOCX_PATH = PROJECT_ROOT / "CareMate_AI_Final_Dissertation_Report.docx"
ARTIFACT_DIR = Path("/Users/prasathkrishna/.gemini/antigravity/brain/124d2c6c-7a64-47e0-8029-d59a39265a4b")
ARTIFACT_DOCX_PATH = ARTIFACT_DIR / "CareMate_AI_Final_Dissertation_Report.docx"
MD_REPORT_PATH = DOCS_DIR / "CareMate_AI_Final_Dissertation_Report.md"
ARTIFACT_MD_PATH = ARTIFACT_DIR / "CareMate_AI_Final_Dissertation_Report.md"

UPLOADED_IMG_DIR = ARTIFACT_DIR / ".user_uploaded"

def main():
    print("=" * 70)
    print("CareMate AI — Building Master Final Dissertation Report (.docx)")
    print("=" * 70)

    doc = Document()

    # Apply VIT Format Section Margins:
    # Left: 1.5 inches, Right: 1.0 inch, Top: 1.0 inch, Bottom: 1.0 inch
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.5)
        section.right_margin = Inches(1.0)

        # Header
        header = section.header
        p_hdr = header.paragraphs[0]
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_hdr = p_hdr.add_run("CareMate AI: An Adaptive Medication Adherence & Preventive Care Assistant")
        r_hdr.font.name = "Times New Roman"
        r_hdr.font.size = Pt(8.5)
        r_hdr.font.color.rgb = RGBColor(120, 120, 120)

        # Footer
        footer = section.footer
        p_ftr = footer.paragraphs[0]
        p_ftr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_ftr = p_ftr.add_run("22MIS0540 – PRASATH KRISHNA AG | SWE3004 – VIT Vellore")
        r_ftr.font.name = "Times New Roman"
        r_ftr.font.size = Pt(8.5)
        r_ftr.font.color.rgb = RGBColor(120, 120, 120)

    # Base Normal Paragraph Style
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(12)
    style_normal.font.color.rgb = RGBColor(30, 41, 59)
    style_normal.paragraph_format.line_spacing = 1.5
    style_normal.paragraph_format.space_after = Pt(6)

    print("[1/11] Building Preliminary Pages (Cover, Declaration, Certificate, Acknowledgement)...")
    add_cover_page(doc)
    add_declaration_page(doc)
    add_certificate_page(doc)
    add_acknowledgement_page(doc)
    add_executive_summary_page(doc)
    add_table_of_contents(doc)
    add_list_of_figures(doc)
    add_list_of_tables(doc)
    add_abbreviations_and_symbols(doc)

    print("[2/11] Building Chapter 1: Introduction...")
    build_chapter_1(doc)

    print("[3/11] Building Chapter 2: Project Description and Goals...")
    build_chapter_2(doc)

    print("[4/11] Building Chapter 3: Technical Specification...")
    build_chapter_3(doc)

    print("[5/11] Building Chapter 4: Design Approach and Details...")
    build_chapter_4(doc)

    print("[6/11] Building Chapter 5: Schedule, Tasks and Milestones...")
    build_chapter_5(doc)

    print("[7/11] Building Chapter 6: Project Implementation and Demonstration...")
    build_chapter_6(doc, UPLOADED_IMG_DIR, DOCS_DIR)

    print("[8/11] Building Chapter 7: Cost Analysis, Results and Discussion...")
    build_chapter_7(doc, UPLOADED_IMG_DIR, DOCS_DIR)

    print("[9/11] Building Chapter 8: Summary and Future Enhancements...")
    build_chapter_8(doc)

    print("[10/11] Building References and Appendices...")
    build_references_and_appendices(doc)

    print(f"[11/11] Saving document to: {OUTPUT_DOCX_PATH}")
    doc.save(str(OUTPUT_DOCX_PATH))

    # Copy to workspace root and artifact directory
    shutil.copyfile(str(OUTPUT_DOCX_PATH), str(ROOT_DOCX_PATH))
    shutil.copyfile(str(OUTPUT_DOCX_PATH), str(ARTIFACT_DOCX_PATH))

    size_mb = OUTPUT_DOCX_PATH.stat().st_size / (1024 * 1024)
    print(f"✅ Successfully generated CareMate AI Final Dissertation Report (.docx)!")
    print(f"   Size: {size_mb:.2f} MB")
    print(f"   Saved to: {OUTPUT_DOCX_PATH}")
    print(f"   Copied to: {ROOT_DOCX_PATH}")
    print(f"   Copied to: {ARTIFACT_DOCX_PATH}")

if __name__ == "__main__":
    main()
