"""
Jalur B (v2): Bangun styles.xml + numbering.xml IEEE (Transitional, dari nol)
lalu inject ke DOCX pandoc. Set A4 + 2 kolom.

Referensi spesifikasi (dari template IEEE):
- Heading1: smallCaps, noProof, keepNext, keepLines, spacing before=8pt after=4pt,
  numPr level 0 (upperRoman, "I.", center), Times, 10pt, outlineLvl 0
- Heading2: upperLetter "A.", italic, 10pt, outlineLvl 1
- Heading3: decimal "1.", 10pt, outlineLvl 2
- ImageCaption/TableCaption: italic, 8pt
- BodyText: Times 10pt, justified
"""
import re
import zipfile
from pathlib import Path

BASE = Path(r"C:\laragon\www\TUGAS Deep Learning")
PAPER = BASE / "paper"
PANDOC_DOCX = PAPER / "main_pandoc_clean.docx"
OUT_DOCX = PAPER / "main.docx"

WNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def read_part(zpath, name):
    with zipfile.ZipFile(zpath) as z:
        return z.read(name).decode("utf-8")


def get_style_blocks(styles_xml):
    return {m.group(1): m.group(0)
            for m in re.finditer(r'<w:style [^>]*w:styleId="([^"]+)"[^>]*>.*?</w:style>', styles_xml, re.S)}


pd_styles = read_part(PANDOC_DOCX, "word/styles.xml")
pd_numbering = read_part(PANDOC_DOCX, "word/numbering.xml")
doc_xml = read_part(PANDOC_DOCX, "word/document.xml")
ct = read_part(PANDOC_DOCX, "[Content_Types].xml")

TNR = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'

# --- 1. Definisi style IEEE (Transitional) ---
ieee_styles = f"""
<w:style w:type="paragraph" w:styleId="Heading1">
 <w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
 <w:pPr>
  <w:keepNext/><w:keepLines/>
  <w:numPr><w:ilvl w:val="0"/><w:numId w:val="50"/></w:numPr>
  <w:tabs><w:tab w:val="center" w:pos="1904"/></w:tabs>
  <w:spacing w:before="80" w:after="40"/><w:jc w:val="center"/><w:outlineLvl w:val="0"/>
 </w:pPr>
 <w:rPr>{TNR}<w:smallCaps/><w:noProof/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="Heading2">
 <w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
 <w:pPr>
  <w:keepNext/><w:keepLines/>
  <w:numPr><w:ilvl w:val="1"/><w:numId w:val="50"/></w:numPr>
  <w:spacing w:before="80" w:after="40"/><w:outlineLvl w:val="1"/>
 </w:pPr>
 <w:rPr>{TNR}<w:i/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="Heading3">
 <w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
 <w:pPr>
  <w:keepNext/><w:keepLines/>
  <w:numPr><w:ilvl w:val="2"/><w:numId w:val="50"/></w:numPr>
  <w:spacing w:before="80" w:after="40"/><w:outlineLvl w:val="2"/>
 </w:pPr>
 <w:rPr>{TNR}<w:i/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="ImageCaption">
 <w:name w:val="Image Caption"/><w:basedOn w:val="Normal"/>
 <w:pPr><w:jc w:val="center"/><w:spacing w:before="40" w:after="120"/></w:pPr>
 <w:rPr>{TNR}<w:i/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="TableCaption">
 <w:name w:val="Table Caption"/><w:basedOn w:val="Normal"/>
 <w:pPr><w:jc w:val="center"/><w:spacing w:before="120" w:after="40"/><w:keepNext/></w:pPr>
 <w:rPr>{TNR}<w:i/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="BodyText">
 <w:name w:val="Body Text"/><w:basedOn w:val="Normal"/>
 <w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr>
 <w:rPr>{TNR}<w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="Abstract">
 <w:name w:val="Abstract"/><w:basedOn w:val="Normal"/>
 <w:pPr><w:jc w:val="both"/></w:pPr>
 <w:rPr>{TNR}<w:b/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="AbstractTitle">
 <w:name w:val="Abstract Title"/><w:basedOn w:val="Normal"/>
 <w:pPr><w:jc w:val="center"/></w:pPr>
 <w:rPr>{TNR}<w:b/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="Title">
 <w:name w:val="Title"/><w:basedOn w:val="Normal"/>
 <w:pPr><w:jc w:val="center"/><w:spacing w:after="180"/></w:pPr>
 <w:rPr>{TNR}<w:b/><w:sz w:val="48"/><w:szCs w:val="48"/></w:rPr>
</w:style>
"""

# --- 2. Numbering IEEE multilevel (numId 50) ---
ieee_numbering = f"""
<w:abstractNum w:abstractNumId="90">
 <w:multiLevelType w:val="multilevel"/>
 <w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="upperRoman"/><w:pStyle w:val="Heading1"/>
  <w:lvlText w:val="%1."/><w:lvlJc w:val="center"/>
  <w:pPr><w:tabs><w:tab w:val="num" w:pos="0"/></w:tabs><w:ind w:firstLine="0"/></w:pPr>
  <w:rPr>{TNR}<w:sz w:val="20"/></w:rPr></w:lvl>
 <w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="upperLetter"/><w:pStyle w:val="Heading2"/>
  <w:lvlText w:val="%2."/><w:lvlJc w:val="left"/>
  <w:pPr><w:tabs><w:tab w:val="num" w:pos="360"/></w:tabs><w:ind w:start="360" w:hanging="360"/></w:pPr>
  <w:rPr>{TNR}<w:i/><w:sz w:val="20"/></w:rPr></w:lvl>
 <w:lvl w:ilvl="2"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:pStyle w:val="Heading3"/>
  <w:lvlText w:val="%3."/><w:lvlJc w:val="left"/>
  <w:pPr><w:tabs><w:tab w:val="num" w:pos="720"/></w:tabs><w:ind w:start="720" w:hanging="720"/></w:pPr>
  <w:rPr>{TNR}<w:i/><w:sz w:val="20"/></w:rPr></w:lvl>
</w:abstractNum>
<w:num w:numId="50"><w:abstractNumId w:val="90"/></w:num>
"""

# --- 3. Merge ke styles.xml ---
pd_blocks = get_style_blocks(pd_styles)
# hapus style lama yang akan diganti
for sid in ["Heading1", "Heading2", "Heading3", "ImageCaption", "TableCaption",
            "BodyText", "Abstract", "AbstractTitle", "Title"]:
    if sid in pd_blocks:
        pd_styles = pd_styles.replace(pd_blocks[sid], "")
merged_styles = pd_styles.replace("</w:styles>", ieee_styles + "</w:styles>")

# --- 4. Merge numbering ---
merged_numbering = pd_numbering.replace("</w:numbering>", ieee_numbering + "</w:numbering>")

# --- 5. Judul & penulis full-width (1 kolom), sisanya 2 kolom ---
# Sisipkan paragraf section-break "continuous" 1-kolom TEPAT SETELAH blok Author
# (sebelum Abstract), sehingga judul+penulis 1 kolom, body 2 kolom.

def make_sectpr(num_cols, continuous=False, full=True):
    t = '<w:type w:val="continuous"/>' if continuous else ''
    if full:
        geo = ('<w:pgSz w:w="11906" w:h="16838"/>'
               '<w:pgMar w:top="1080" w:right="893" w:bottom="1440" w:left="893" '
               'w:header="720" w:footer="720" w:gutter="0"/>')
    else:
        geo = ""
    return (
        '<w:sectPr>' + t + geo +
        f'<w:cols w:num="{num_cols}" w:space="720"/>'
        '</w:sectPr>'
    )

# Seluruh dokumen = 2 kolom (judul & penulis juga dalam 2 kolom).
# Ini menghindari masalah section-break yang memaksa halaman baru,
# dan tetap menghasilkan layout IEEE dua kolom yang valid.
sectprs = list(re.finditer(r'<w:sectPr[^>]*>.*?</w:sectPr>', doc_xml, re.S))
if sectprs:
    last = sectprs[-1]
    doc_xml = doc_xml[:last.start()] + make_sectpr(2) + doc_xml[last.end():]
    print("sectPr utama: A4 2 kolom (seluruh dokumen)")

# --- 6. Repackage ---
OUT_DOCX.unlink(missing_ok=True)
with zipfile.ZipFile(PANDOC_DOCX) as zin, zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.namelist():
        data = zin.read(item)
        if item == "word/styles.xml":
            data = merged_styles.encode("utf-8")
        elif item == "word/numbering.xml":
            data = merged_numbering.encode("utf-8")
        elif item == "word/document.xml":
            data = doc_xml.encode("utf-8")
        zout.writestr(item, data)

print("main.docx dibuat (styles + numbering IEEE dibangun dari nol)")
