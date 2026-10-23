# -*- coding: utf-8 -*-
import csv, json, urllib.request, re, xml.etree.ElementTree as ET

def get_crossref(doi):
    url = f"https://api.crossref.org/works/{doi}"
    req = urllib.request.Request(url, headers={'User-Agent': 'ResearchAudit/1.0 (mailto:audit@univ.ac.id)'})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            d = json.loads(r.read().decode('utf-8'))['message']
            title = d.get('title', [''])[0]
            fa = d.get('author', [{}])[0].get('family', '')
            return True, title, fa
    except Exception as e:
        return False, str(e), ""

def get_arxiv(aid):
    url = f"http://export.arxiv.org/api/query?id_list={aid}"
    req = urllib.request.Request(url, headers={'User-Agent': 'ResearchAudit/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            root = ET.fromstring(r.read().decode('utf-8'))
            ns = {'atom': 'http://www.w3.org/2005/Atom'}
            entry = root.find('atom:entry', ns)
            if entry is not None:
                title = entry.find('atom:title', ns).text.strip().replace('\n', ' ')
                fa = entry.find('atom:author/atom:name', ns).text.strip()
                return True, title, fa
            return False, "No entry", ""
    except Exception as e:
        return False, str(e), ""

with open("literature/metadata.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

table_rows = []
for r in rows:
    pid = r['id']
    m_title = r['judul']
    doi = r['doi']
    url = r['url']
    
    if doi.startswith("10.48550/arXiv.") or "arxiv.org/abs/" in url:
        m = re.search(r'(\d{4}\.\d{4,5})', doi if doi.startswith("10.48550/arXiv.") else url)
        aid = m.group(1)
        ok, api_title, fa = get_arxiv(aid)
        source = f"arXiv:{aid}"
    elif doi and doi != "TIDAK ADA DOI":
        ok, api_title, fa = get_crossref(doi)
        source = f"Crossref:{doi}"
    else:
        ok = False
        api_title = "Tidak ada DOI / Arsip Institusi"
        fa = ""
        source = "None"
    
    # Check match (case insensitive normalized)
    norm_m = re.sub(r'[^a-zA-Z0-9]', '', m_title.lower())
    norm_a = re.sub(r'[^a-zA-Z0-9]', '', api_title.lower())
    
    match_status = "TIDAK COCOK"
    if ok:
        if norm_m in norm_a or norm_a in norm_m or norm_m[:30] == norm_a[:30]:
            match_status = "COCOK (MATCH)"
        else:
            match_status = "MISMATCH"
    else:
        if r['status'] == "UNVERIFIED":
            match_status = "UNVERIFIED (HTTP 404)"
        elif doi == "TIDAK ADA DOI":
            match_status = "NON-DOI (Tesis/Laporan)"
        else:
            match_status = f"ERROR ({api_title[:20]})"
            
    table_rows.append({
        'id': pid,
        'judul_metadata': m_title,
        'judul_API': api_title,
        'source': source,
        'cocok': match_status
    })

print("Generated table rows:", len(table_rows))
with open("literature/mechanical_verification_results.json", "w", encoding="utf-8") as f:
    json.dump(table_rows, f, indent=2, ensure_ascii=False)
