import fitz

doc = fitz.open('literature/pdf/2026Weng_MultiResolutionLatencyAccuracy.pdf')
print('=== WENG 2026 SEARCH ===')
for i in range(len(doc)):
    txt = doc[i].get_text()
    for kw in ['hardware', 'gpu', 'nvidia', 'rtx', 'geforce', 'orin', 'platform', 'dedicated', '50 ms', '100 ms', '150 ms', 'budget']:
        if kw in txt.lower():
            for line in txt.split('\n'):
                if kw in line.lower():
                    clean_line = line.encode('ascii', errors='replace').decode('ascii').strip()
                    if clean_line:
                        print(f'P{i+1} [{kw}]: {clean_line}')
