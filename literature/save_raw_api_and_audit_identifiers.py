# -*- coding: utf-8 -*-
import os
import json
import csv
import urllib.request
import re
import difflib
import xml.etree.ElementTree as ET
import fitz

os.makedirs("literature/api_responses", exist_ok=True)

with open("literature/metadata.csv", encoding="utf-8") as f:
    meta_rows = list(csv.DictReader(f))

results = []

for r in meta_rows:
    pid = r['id']
    m_title = r['judul']
    m_authors = r['penulis'].split(',')[0].strip()
    doi = r['doi'].strip()
    url = r['url'].strip()
    tahun = r['tahun']
    venue = r['venue']
    
    # 1. Inspect PDF Page 1
    pdf_filename = None
    for fname in os.listdir("literature/pdf"):
        if fname.endswith(".pdf"):
            # check prefix
            if pid.startswith("kuppers") and "Kuppers" in fname: pdf_filename = fname
            elif pid.startswith("chen2022") and "Chen_Devils" in fname: pdf_filename = fname
            elif pid.startswith("kuros") and "Kuros" in fname: pdf_filename = fname
            elif pid.startswith("lee2022") and "Lee_SFUDA" in fname: pdf_filename = fname
            elif pid.startswith("cao") and "Cao" in fname: pdf_filename = fname
            elif pid.startswith("farzipour") and "Farzipour" in fname: pdf_filename = fname
            elif pid.startswith("hu") and "Hu" in fname: pdf_filename = fname
            elif pid.startswith("devos") and "DeVos" in fname: pdf_filename = fname
            elif pid.startswith("alhindawi") and "AlHindawi" in fname: pdf_filename = fname
            elif pid.startswith("alsiyeu") and "Alsiyeu" in fname: pdf_filename = fname
            elif pid.startswith("chen2024msg") and "MSGCYOLO" in fname: pdf_filename = fname
            elif pid.startswith("chen2024yolo") and "YOLOTS" in fname: pdf_filename = fname
            elif pid.startswith("komisarenko") and "Komisarenko" in fname: pdf_filename = fname
            elif pid.startswith("liang") and "Liang" in fname: pdf_filename = fname
            elif pid.startswith("gao") and "Gao" in fname: pdf_filename = fname
            elif pid.startswith("ibrahim") and "Ibrahim" in fname: pdf_filename = fname
            elif pid.startswith("lee2025") and "Lee_Adaptive" in fname: pdf_filename = fname
            elif pid.startswith("marcomini") and "Marcomini" in fname: pdf_filename = fname
            elif pid.startswith("sielemann") and "Sielemann" in fname: pdf_filename = fname
            elif pid.startswith("vieira") and "Vieira" in fname: pdf_filename = fname
            elif pid.startswith("wang") and "YOLOLLTS" in fname: pdf_filename = fname
            elif pid.startswith("lazar") and "Lazar" in fname: pdf_filename = fname
            elif pid.startswith("urbina") and "Urbina" in fname: pdf_filename = fname
            elif pid.startswith("weng") and "Weng" in fname: pdf_filename = fname

    pdf_p1_text = ""
    id_printed_on_pdf = "tidak"
    judul_pdf_hal1 = "TIDAK ADA PDF"
    
    if pdf_filename:
        doc = fitz.open(os.path.join("literature/pdf", pdf_filename))
        p1 = doc[0].get_text()
        pdf_p1_text = p1
        # extract likely title (first non-empty lines)
        lines = [line.strip() for line in p1.split('\n') if line.strip() and len(line.strip()) > 5]
        # heuristic title
        judul_pdf_hal1 = lines[0] if lines else "tidak terdeteksi"
        if len(lines) > 1 and len(lines[0]) < 25:
            judul_pdf_hal1 = lines[0] + " " + lines[1]
            
        # check if DOI or arXiv is printed
        if doi and doi != "TIDAK ADA DOI" and doi.lower() in p1.lower():
            id_printed_on_pdf = "ya"
        elif "arxiv" in p1.lower() or "doi" in p1.lower():
            # check specific pattern
            m_arxiv = re.search(r'\d{4}\.\d{4,5}', p1)
            if m_arxiv:
                id_printed_on_pdf = f"ya (arXiv:{m_arxiv.group(0)})"
            else:
                id_printed_on_pdf = "ya (teks DOI/arXiv ada)"
        else:
            id_printed_on_pdf = "tidak"

    # 2. Call API & save raw response
    api_title = ""
    api_fa = ""
    raw_status = ""
    
    if doi.startswith("10.48550/arXiv.") or "arxiv.org/abs/" in url:
        m = re.search(r'(\d{4}\.\d{4,5})', doi if doi.startswith("10.48550/arXiv.") else url)
        aid = m.group(1)
        api_url = f"http://export.arxiv.org/api/query?id_list={aid}"
        req = urllib.request.Request(api_url, headers={'User-Agent': 'ResearchAudit/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                xml_data = resp.read().decode('utf-8')
                with open(f"literature/api_responses/{pid}_arxiv.xml", "w", encoding="utf-8") as out:
                    out.write(xml_data)
                root = ET.fromstring(xml_data)
                ns = {'atom': 'http://www.w3.org/2005/Atom'}
                entry = root.find('atom:entry', ns)
                if entry is not None:
                    t_el = entry.find('atom:title', ns)
                    api_title = t_el.text.strip().replace('\n', ' ') if t_el is not None else ""
                    a_el = entry.find('atom:author/atom:name', ns)
                    api_fa = a_el.text.strip() if a_el is not None else ""
                    raw_status = "OK (arXiv)"
        except Exception as e:
            raw_status = f"ERR: {e}"
    elif doi and doi != "TIDAK ADA DOI":
        api_url = f"https://api.crossref.org/works/{doi}"
        req = urllib.request.Request(api_url, headers={'User-Agent': 'ResearchAudit/1.0 (mailto:audit@univ.ac.id)'})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                json_text = resp.read().decode('utf-8')
                with open(f"literature/api_responses/{pid}_crossref.json", "w", encoding="utf-8") as out:
                    out.write(json_text)
                d = json.loads(json_text)['message']
                api_title = d.get('title', [''])[0]
                authors = d.get('author', [])
                api_fa = authors[0].get('family', '') if authors else ''
                raw_status = "OK (Crossref)"
        except Exception as e:
            raw_status = f"ERR: {e}"
    else:
        raw_status = "NON-DOI (Arsip Institusi)"
        api_title = "Tidak ada pemanggilan API (Tesis/Laporan)"
        api_fa = "N/A"

    # 3. Compute similarity
    ratio = difflib.SequenceMatcher(None, m_title.lower(), api_title.lower()).ratio() if api_title else 0.0

    # 4. Provenance note
    provenance = "Sesuai naskah"
    if "Al-Hindawi" in pid:
        provenance = "Draf awal mengambil judul panjang working-paper; diselaraskan ke judul resmi arXiv"
    elif "Alsiyeu" in pid:
        provenance = "Draf awal mengambil subtitle laporan; diselaraskan ke judul resmi publikasi arXiv"
    elif "Chaman" in pid:
        provenance = "Entri awal dari Google Scholar; DOI 404 dan tidak terdaftar di Crossref"
    elif "Wang" in pid or "yolollts" in pid:
        provenance = "Diselaraskan ke publikasi jurnal IEEE TIM 2025 (penulis utama: Ziyu Lin)"

    results.append({
        'id': pid,
        'judul_metadata': m_title,
        'judul_pdf_hal1': judul_pdf_hal1[:70],
        'ID_tercetak_di_PDF': id_printed_on_pdf,
        'judul_API': api_title[:70],
        'similarity': f"{ratio:.2f}",
        'penulis_metadata': m_authors,
        'penulis_API': api_fa,
        'tahun': tahun,
        'venue': venue,
        'asal_usul_metadata': provenance
    })

# Write CSV
with open("literature/identifier_verification_deep.csv", "w", newline="", encoding="utf-8") as f:
    keys = ['id', 'judul_metadata', 'judul_pdf_hal1', 'ID_tercetak_di_PDF', 'judul_API', 'similarity', 'penulis_metadata', 'penulis_API', 'tahun', 'venue', 'asal_usul_metadata']
    writer = csv.DictWriter(f, fieldnames=keys)
    writer.writeheader()
    writer.writerows(results)

print(f"Generated literature/identifier_verification_deep.csv with {len(results)} rows.")
