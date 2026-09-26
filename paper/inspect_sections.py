import zipfile
import re

tpl = r"C:\laragon\www\TUGAS Deep Learning\paper\conference-template-a4.docx"
z = zipfile.ZipFile(tpl)
d = z.read("word/document.xml").decode("utf-8")

for m in re.finditer(r"<w:p[ >].*?</w:p>", d, re.S):
    para = m.group(0)
    if "<w:sectPr" in para:
        txt = re.sub(r"<[^>]+>", "", para)[:70].strip()
        cols = re.search(r'w:cols w:num="(\d+)"', para)
        print("cols=", cols.group(1) if cols else "1", "| text:", repr(txt))
