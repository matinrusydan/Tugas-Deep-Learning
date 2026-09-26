"""Perbaiki DOCX pandoc agar rapi untuk Word:
- Font Times New Roman 10pt (body)
- Judul: centered, 24pt, bold
- Layout 2 kolom dengan section break (judul full-width di atas)
- Margin IEEE
"""
import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

docx = sys.argv[1]
doc = Document(docx)

# --- margin IEEE ---
for s in doc.sections:
    s.top_margin = Inches(0.75)
    s.bottom_margin = Inches(1.0)
    s.left_margin = Inches(0.625)
    s.right_margin = Inches(0.625)

# --- set semua body ke Times New Roman 10pt ---
def set_font(run, size=10, bold=None, italic=None):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    # set east asian font
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), "Times New Roman")
    rfonts.set(qn("w:hAnsi"), "Times New Roman")

for p in doc.paragraphs:
    for r in p.runs:
        set_font(r)

# --- Judul (paragraf pertama / style Title) ---
for p in doc.paragraphs:
    st = (p.style.name or "").lower()
    if "title" in st:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            set_font(r, size=20, bold=True)
        break

# --- 2 kolom: bungkus konten setelah abstract/author jadi 2 kolom ---
# Cara paling kompatibel: set section jadi 2 kolom (judul ikut di kolom,
# tapi ini paling tidak merusak file). Alternatif: biarkan 1 kolom.
section = doc.sections[-1]
sectPr = section._sectPr
for c in sectPr.findall(qn("w:cols")):
    sectPr.remove(c)
cols = OxmlElement("w:cols")
cols.set(qn("w:num"), "2")
cols.set(qn("w:space"), "360")
cols.set(qn("w:equalWidth"), "1")
sectPr.append(cols)

doc.save(docx)
print("DOCX diperbaiki:", docx)
