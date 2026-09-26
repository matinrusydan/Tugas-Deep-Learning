"""Inspeksi struktur template IEEE: jumlah section, urutan paragraf+style, tabel, gambar."""
from docx import Document
from docx.oxml.ns import qn

tpl = r"C:\laragon\www\TUGAS Deep Learning\paper\conference-template-a4.docx"
doc = Document(tpl)

print("Jumlah section:", len(doc.sections))
for i, s in enumerate(doc.sections):
    cols = s._sectPr.find(qn("w:cols"))
    ncol = cols.get(qn("w:num")) if cols is not None else "1(default)"
    print(f"  section {i}: cols={ncol}, start_type={s.start_type}")

print("\nJumlah paragraf:", len(doc.paragraphs))
print("Jumlah tabel:", len(doc.tables))
print("\nParagraf awal (style | text[:50]):")
for i, p in enumerate(doc.paragraphs[:25]):
    st = p._p.find(qn("w:pPr"))
    sid = None
    if st is not None:
        ps = st.find(qn("w:pStyle"))
        if ps is not None:
            sid = ps.get(qn("w:val"))
    print(f"  {i:2d} [{sid}] {p.text[:55]}")
