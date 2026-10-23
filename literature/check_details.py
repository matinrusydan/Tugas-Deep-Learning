import fitz

with open('literature/check_details_out.txt', 'w', encoding='utf-8') as out:
    # 1. Sielemann Table II
    doc_siele = fitz.open("literature/pdf/2025Sielemann_SynsetSignsetGermany.pdf")
    out.write("=== Sielemann Page 5-6 Text ===\n")
    out.write(doc_siele[4].get_text() + "\n" + doc_siele[5].get_text() + "\n")

    # 2. Weng 2026
    doc_weng = fitz.open("literature/pdf/2026Weng_MultiResolutionLatencyAccuracy.pdf")
    out.write("\n=== Weng 2026 Search ===\n")
    for i, page in enumerate(doc_weng):
        t = page.get_text()
        lines = [l.strip() for l in t.split('\n') if any(k in l.lower() for k in ['driving score', 'latency', 'budget', '84.', 'overshoot', 'ms'])]
        if lines:
            out.write(f"Page {i+1}:\n" + '\n'.join(lines[:10]) + '\n---\n')

    # 3. Chen 2022
    doc_chen = fitz.open("literature/pdf/2022Chen_DevilsOfOpenpilotL2.pdf")
    out.write("\n=== Chen 2022 Search ===\n")
    for i, page in enumerate(doc_chen):
        t = page.get_text()
        lines = [l.strip() for l in t.split('\n') if any(k in l.lower() for k in ['driving score', 'score', 'latency', '82.', 'fps', 'ms'])]
        if lines:
            out.write(f"Page {i+1}:\n" + '\n'.join(lines[:10]) + '\n---\n')

print("Wrote check_details_out.txt")
