import fitz
import os
import re

pdf_dir = 'literature/pdf'

def search_pdf(fname, patterns):
    doc = fitz.open(os.path.join(pdf_dir, fname))
    findings = []
    for page_idx, page in enumerate(doc):
        text = page.get_text()
        for pat in patterns:
            matches = list(re.finditer(pat, text, re.IGNORECASE))
            for m in matches:
                start = max(0, m.start() - 100)
                end = min(len(text), m.end() + 100)
                snippet = text[start:end].replace('\n', ' ')
                findings.append({
                    'page': page_idx + 1,
                    'pattern': pat,
                    'snippet': snippet.strip()
                })
    return findings

# Check Sielemann 2025
print("=== Checking Sielemann 2025 ===")
siele_res = search_pdf("2025Sielemann_SynsetSignsetGermany.pdf", [r'18\.4', r'drop', r'accuracy', r'GTSRB'])
for r in siele_res[:10]:
    print(f"P.{r['page']} [{r['pattern']}]: {r['snippet']}")

# Check Marcomini 2025
print("\n=== Checking Marcomini 2025 ===")
marco_res = search_pdf("2025Marcomini_ETS2VideoGameDetection.pdf", [r'roadside', r'cabin', r'cockpit', r'windshield', r'view', r'angle', r'99\.1', r'camera'])
for r in marco_res[:10]:
    print(f"P.{r['page']} [{r['pattern']}]: {r['snippet']}")

# Check Lazar 2026
print("\n=== Checking Lazar 2026 ===")
lazar_res = search_pdf("2026Lazar_MultiModalTSRDualMotion.pdf", [r'0\.49', r'OMR', r'dual motion', r'25\s*m', r'non-linear', r'perspective'])
for r in lazar_res[:10]:
    print(f"P.{r['page']} [{r['pattern']}]: {r['snippet']}")

# Check Urbina-Dominguez 2026
print("\n=== Checking Urbina-Dominguez 2026 ===")
urbina_res = search_pdf("2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf", [r'73', r'94\.7', r'temporal', r'voice', r'alert', r'false'])
for r in urbina_res[:10]:
    print(f"P.{r['page']} [{r['pattern']}]: {r['snippet']}")

# Check Weng 2026
print("\n=== Checking Weng 2026 ===")
weng_res = search_pdf("2026Weng_MultiResolutionLatencyAccuracy.pdf", [r'100\s*ms', r'50\s*ms', r'latency', r'sensing-to-actuation', r'84\.1'])
for r in weng_res[:10]:
    print(f"P.{r['page']} [{r['pattern']}]: {r['snippet']}")

# Check Chen 2022
print("\n=== Checking Chen 2022 ===")
chen_res = search_pdf("2022Chen_DevilsOfOpenpilotL2.pdf", [r'50\s*ms', r'82\.4', r'Supercombo', r'latency'])
for r in chen_res[:10]:
    print(f"P.{r['page']} [{r['pattern']}]: {r['snippet']}")
