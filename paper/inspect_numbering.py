import zipfile
import re

for path, label in [
    (r"C:\laragon\www\TUGAS Deep Learning\paper\conference-template-a4.docx", "TEMPLATE"),
    (r"C:\laragon\www\TUGAS Deep Learning\paper\main_pandoc_clean.docx", "PANDOC"),
    (r"C:\laragon\www\TUGAS Deep Learning\paper\main_A.docx", "RESULT_A"),
]:
    z = zipfile.ZipFile(path)
    names = z.namelist()
    has_num = "word/numbering.xml" in names
    ct = z.read("[Content_Types].xml").decode("utf-8")
    print(f"=== {label} ===")
    print("  numbering.xml :", has_num)
    print("  CT numbering  :", "numbering" in ct)
    if has_num:
        n = z.read("word/numbering.xml").decode("utf-8")
        print("  numIds        :", sorted(set(re.findall(r'<w:num w:numId="(\d+)"', n))))
    # rels
    rels = z.read("word/_rels/document.xml.rels").decode("utf-8")
    print("  rels numbering:", "numbering" in rels)
