"""
Jalur A (v2): Inject style + numbering template IEEE ke DOCX pandoc, set A4 2-kolom.
Perbaikan: registrasi numbering.xml di [Content_Types].xml + set section.
"""
import re
import zipfile
from pathlib import Path

BASE = Path(r"C:\laragon\www\TUGAS Deep Learning")
PAPER = BASE / "paper"
PANDOC_DOCX = PAPER / "main_pandoc_clean.docx"
TPL_DOCX = PAPER / "conference-template-a4.docx"
OUT_DOCX = PAPER / "main_A.docx"


def read_part(zpath, name):
    with zipfile.ZipFile(zpath) as z:
        return z.read(name).decode("utf-8")


def get_style_blocks(styles_xml):
    return {m.group(1): m.group(0)
            for m in re.finditer(r'<w:style [^>]*w:styleId="([^"]+)"[^>]*>.*?</w:style>', styles_xml, re.S)}


def strict_to_transitional(xml):
    """Konversi namespace OOXML Strict (purl.oclc.org/ooxml) -> Transitional (schemas.openxmlformats.org)."""
    return (xml
            .replace("http://purl.oclc.org/ooxml/wordprocessingml/main",
                     "http://schemas.openxmlformats.org/wordprocessingml/2006/main")
            .replace("http://purl.oclc.org/ooxml/officeDocument/relationships",
                     "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
            .replace("http://purl.oclc.org/ooxml/drawingml/main",
                     "http://schemas.openxmlformats.org/drawingml/2006/main"))


tpl_styles = read_part(TPL_DOCX, "word/styles.xml")
pd_styles = read_part(PANDOC_DOCX, "word/styles.xml")
tpl_blocks = get_style_blocks(tpl_styles)
pd_blocks = get_style_blocks(pd_styles)

missing = {k: v for k, v in pd_blocks.items() if k not in tpl_blocks}
extra = "".join(missing.values())
merged_styles = tpl_styles.replace("</w:styles>", extra + "</w:styles>")
# konversi namespace Strict -> Transitional
merged_styles = strict_to_transitional(merged_styles)
print("styles.xml: namespace dikonversi ke Transitional")

tpl_numbering = read_part(TPL_DOCX, "word/numbering.xml")
pd_numbering = read_part(PANDOC_DOCX, "word/numbering.xml")

# Merge numbering: template (punya numId 4 untuk Heading1) + pandoc (numId 1000+)
# Ambil abstractNum & num dari kedua file, gabung, hindari duplikasi id.
def num_ids(xml):
    return set(int(x) for x in re.findall(r'<w:num w:numId="(\d+)"', xml))

def abs_ids(xml):
    return set(int(x) for x in re.findall(r'<w:abstractNum w:abstractNumId="(\d+)"', xml))

# Ambil blok <w:num> dan <w:abstractNum> dari pandoc yang tidak ada di template
pd_abs = re.findall(r'<w:abstractNum .*?</w:abstractNum>', pd_numbering, re.S)
pd_num = re.findall(r'<w:num .*?</w:num>', pd_numbering, re.S)
tpl_abs_ids = abs_ids(tpl_numbering)
tpl_num_ids = num_ids(tpl_numbering)

extra_abs = "".join(
    b for b in pd_abs
    if int(re.search(r'abstractNumId="(\d+)"', b).group(1)) not in tpl_abs_ids
)
extra_num = "".join(
    b for b in pd_num
    if int(re.search(r'numId="(\d+)"', b).group(1)) not in tpl_num_ids
)
merged_numbering = tpl_numbering.replace("</w:numbering>", extra_abs + extra_num + "</w:numbering>")
merged_numbering = strict_to_transitional(merged_numbering)
print("numbering di-merge + namespace Transitional: numId template +", len(extra_num.split("<w:num ")) - 1, "dari pandoc")

doc_xml = read_part(PANDOC_DOCX, "word/document.xml")

# --- Inject numPr eksplisit ke paragraf heading (agar numbering I/II/III muncul) ---
# Pemetaan: Heading1 -> ilvl 0, Heading2 -> ilvl 1, Heading3 -> ilvl 2 ...
heading_levels = {"Heading1": 0, "Heading2": 1, "Heading3": 2, "Heading4": 3, "Heading5": 4}

def add_numpr(match):
    block = match.group(0)
    style = match.group(1)
    ilvl = heading_levels.get(style)
    if ilvl is None:
        return block
    numpr = f'<w:numPr><w:ilvl w:val="{ilvl}"/><w:numId w:val="4"/></w:numPr>'
    # sisipkan numPr setelah pStyle
    return re.sub(
        rf'(<w:pStyle w:val="{style}"[^>]*/>)',
        rf'\1{numpr}',
        block,
        count=1
    )

# Proses tiap paragraf: <w:p>...<w:pStyle w:val="HeadingN"/>...</w:p>
def process_paragraph(m):
    para = m.group(0)
    sm = re.search(r'<w:pStyle w:val="(Heading\d)"\s*/>', para)
    if sm and sm.group(1) in heading_levels:
        ilvl = heading_levels[sm.group(1)]
        numpr = f'<w:numPr><w:ilvl w:val="{ilvl}"/><w:numId w:val="4"/></w:numPr>'
        para = para.replace(sm.group(0), sm.group(0) + numpr, 1)
    return para

doc_xml = re.sub(r'<w:p\b.*?</w:p>', process_paragraph, doc_xml, flags=re.S)
print("numPr diinject ke heading")

# --- Set section A4 + margin IEEE + 2 kolom di document.xml ---
# Ganti seluruh w:sectPr terakhir dengan versi A4 2-kolom
new_sectpr = (
    '<w:sectPr>'
    '<w:pgSz w:w="595.30pt" w:h="841.90pt" w:code="9"/>'
    '<w:pgMar w:top="54pt" w:right="44.65pt" w:bottom="72pt" w:left="44.65pt" '
    'w:header="36pt" w:footer="36pt" w:gutter="0pt"/>'
    '<w:cols w:num="2" w:space="36pt"/>'
    '</w:sectPr>'
)
sectprs = list(re.finditer(r'<w:sectPr[^>]*>.*?</w:sectPr>', doc_xml, re.S))
if sectprs:
    # ganti yang terakhir saja (section utama)
    last = sectprs[-1]
    doc_xml = doc_xml[:last.start()] + new_sectpr + doc_xml[last.end():]
    print("sectPr diganti (A4, 2 kolom)")

# --- Content_Types: pastikan ada override untuk numbering.xml ---
ct = read_part(PANDOC_DOCX, "[Content_Types].xml")
if "numbering.xml" not in ct:
    ct = ct.replace(
        "</Types>",
        '<Override PartName="/word/numbering.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
        "</Types>"
    )
    print("Content_Types: numbering override ditambahkan")

# --- Repackage ---
OUT_DOCX.unlink(missing_ok=True)
with zipfile.ZipFile(PANDOC_DOCX) as zin, zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.namelist():
        data = zin.read(item)
        if item == "word/styles.xml":
            data = merged_styles.encode("utf-8")
        elif item == "word/document.xml":
            data = doc_xml.encode("utf-8")
        elif item == "[Content_Types].xml":
            data = ct.encode("utf-8")
        elif item == "word/numbering.xml":
            data = merged_numbering.encode("utf-8")
        zout.writestr(item, data)

print("main_A.docx (v2) dibuat")
