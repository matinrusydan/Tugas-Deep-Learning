import fitz

def check_pdf(filename, terms):
    doc = fitz.open(f'literature/pdf/{filename}')
    print(f'=== {filename} ===')
    found_any = False
    for page_idx in range(len(doc)):
        text = doc[page_idx].get_text()
        for t in terms:
            if t.lower() in text.lower():
                found_any = True
                print(f'Page {page_idx+1}: found "{t}"')
                idx = 0
                while True:
                    idx = text.lower().find(t.lower(), idx)
                    if idx == -1:
                        break
                    start = max(0, idx - 80)
                    end = min(len(text), idx + 120)
                    snip = text[start:end].replace('\n', ' ')
                    print(f'   Snippet: {snip}')
                    idx += len(t)
    if not found_any:
        print('NONE FOUND for terms:', terms)

print('--- AUDIT TERMS POINT 3 ---')
check_pdf('2026Lazar_MultiModalTSRDualMotion.pdf', ['automotive grade', 'soc', '20 ms', '20ms'])
check_pdf('2023Farzipour_LocalVisionTransformer.pdf', ['belgian', 'ptsd', 'persian', '99.8'])
check_pdf('2022Kuros_DeepQuantumNN.pdf', ['500 ms', '500ms', 'latency', 'runtime'])
check_pdf('2025Lee_AdaptivePIDLongitudinalTracking.pdf', ['1 ms', '1ms', 'computation time', 'execution time'])
check_pdf('2026Weng_MultiResolutionLatencyAccuracy.pdf', ['dedicated automotive', 'automotive gpu', '50 ms', '50ms', '100 ms', '150 ms'])
