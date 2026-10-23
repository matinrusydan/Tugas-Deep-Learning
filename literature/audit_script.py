import fitz
import os
import csv
import re

pdf_dir = 'literature/pdf'
files = os.listdir(pdf_dir)

with open('literature/metadata.csv', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

out_lines = []
out_lines.append(f"Total rows in metadata.csv: {len(rows)}")
out_lines.append(f"Total files in literature/pdf: {len(files)}")

# Map each row to a PDF
for r in rows:
    pid = r['id']
    target_file = None
    for f in files:
        year_str = str(r['tahun'])
        author_first = r['penulis'].split()[0].replace(',', '').replace('Küppers', 'Kuppers')
        if year_str in f and author_first.lower() in f.lower():
            target_file = f
            break
        elif pid[:6] in f.lower():
            target_file = f
            break
    
    if not target_file:
        out_lines.append(f"\n==================================================")
        out_lines.append(f"ID: {pid} | STATUS: TIDAK ADA PDF")
        out_lines.append(f"Metadata Title: {r['judul']}")
        out_lines.append(f"Metadata Author: {r['penulis']}")
        out_lines.append(f"Metadata Year: {r['tahun']} | Venue: {r['venue']}")
        out_lines.append(f"Metadata DOI: {r['doi']} | URL: {r['url']}")
        continue

    doc = fitz.open(os.path.join(pdf_dir, target_file))
    p1 = doc[0].get_text()
    
    out_lines.append(f"\n==================================================")
    out_lines.append(f"ID: {pid} | PDF: {target_file}")
    out_lines.append(f"Metadata Title: {r['judul']}")
    out_lines.append(f"Metadata Author: {r['penulis']}")
    out_lines.append(f"Metadata Year: {r['tahun']} | Venue: {r['venue']}")
    out_lines.append(f"Metadata DOI: {r['doi']} | URL: {r['url']}")
    out_lines.append(f"--- First 800 chars of Page 1 ---")
    out_lines.append(p1[:800].strip())

with open('literature/audit_p1_results.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out_lines))

print("Audit script finished successfully.")
