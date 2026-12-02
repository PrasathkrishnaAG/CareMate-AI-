"""
CareMate AI — Master Final Dissertation Generator (70+ Pages)
SWE3004 – Software Design and Development Project
Submitted in partial fulfillment of the requirements for the degree of
Master of Technology in Software Engineering
Department of Software and Systems Engineering, School of Computer Science Engineering and Information Systems, VIT, Vellore.

Student: PRASATH KRISHNA AG (22MIS0540)
Guide: Prof. MOHANRAJ G, Assistant Professor Sr. Grade 2
"""

import os
import sys
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = PROJECT_ROOT / "docs"
DOCS_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_DOCX_PATH = DOCS_DIR / "CareMate_AI_Final_Dissertation_Report.docx"
ROOT_DOCX_PATH = PROJECT_ROOT / "CareMate_AI_Final_Dissertation_Report.docx"
ARTIFACT_DIR = Path("/Users/prasathkrishna/.gemini/antigravity/brain/124d2c6c-7a64-47e0-8029-d59a39265a4b")
ARTIFACT_DOCX_PATH = ARTIFACT_DIR / "CareMate_AI_Final_Dissertation_Report.docx"
MD_REPORT_PATH = DOCS_DIR / "CareMate_AI_Final_Dissertation_Report.md"

UPLOADED_IMG_DIR = ARTIFACT_DIR / ".user_uploaded"

# XML helpers for styling
def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=160, right=160):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="D3D3D3"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{color}"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>
            <w:insideV w:val="single" w:sz="4" w:space="0" w:color="{color}"/>
            <w:left w:val="single" w:sz="6" w:space="0" w:color="{color}"/>
            <w:right w:val="single" w:sz="6" w:space="0" w:color="{color}"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def format_paragraph(p, space_before=0, space_after=6, line_spacing=1.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=0.0):
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    p.alignment = align
    if first_indent > 0:
        p.paragraph_format.first_line_indent = Inches(first_indent)

def add_body_p(doc, text, first_indent=0.5):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=0, space_after=6, line_spacing=1.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=first_indent)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    return p

def add_first_p(doc, text):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=2, space_after=6, line_spacing=1.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=0.0)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    return p

def add_chapter_heading(doc, chapter_num, title):
    doc.add_page_break()
    p1 = doc.add_paragraph()
    format_paragraph(p1, space_before=18, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r1 = p1.add_run(f"CHAPTER {chapter_num}")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(14)
    r1.font.bold = True

    p2 = doc.add_paragraph()
    format_paragraph(p2, space_before=0, space_after=18, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r2 = p2.add_run(title.upper())
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(14)
    r2.font.bold = True

def add_h2(doc, title):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=12, space_after=6, line_spacing=1.25, align=WD_ALIGN_PARAGRAPH.LEFT)
    r = p.add_run(title)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    return p

def add_h3(doc, title):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=8, space_after=4, line_spacing=1.25, align=WD_ALIGN_PARAGRAPH.LEFT)
    r = p.add_run(title)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.italic = True
    return p

def add_table_caption(doc, table_num, title):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=8, space_after=4, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
    r = p.add_run(f"Table {table_num} {title}")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.bold = True

def add_figure_caption(doc, fig_num, title):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=4, space_after=12, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run(f"Fig. {fig_num} {title}")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.bold = True

def add_equation(doc, eq_text, eq_label):
    p = doc.add_paragraph()
    format_paragraph(p, space_before=6, space_after=6, line_spacing=1.2, align=WD_ALIGN_PARAGRAPH.RIGHT)
    r_eq = p.add_run(f"{eq_text:60s}")
    r_eq.font.name = "Times New Roman"
    r_eq.font.size = Pt(11)
    r_eq.font.italic = True
    r_lbl = p.add_run(f"({eq_label})")
    r_lbl.font.name = "Times New Roman"
    r_lbl.font.size = Pt(11)

def add_code_block(doc, code_str, title=""):
    if title:
        p_t = doc.add_paragraph()
        format_paragraph(p_t, space_before=6, space_after=2, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
        r_t = p_t.add_run(title)
        r_t.font.name = "Times New Roman"
        r_t.font.size = Pt(10)
        r_t.font.bold = True

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_background(cell, "F8FAFC")
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(code_str)
    run.font.name = "Courier New"
    run.font.size = Pt(9.5)
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(4)

print("Base setup complete.")
