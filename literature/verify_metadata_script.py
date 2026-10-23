import csv, os, sys, re
import pymupdf

pdf_map = {
    'kuppers2021bayesian': '2021Kuppers_BayesianConfidenceCalibration.pdf',
    'chen2022openpilot': '2022Chen_DevilsOfOpenpilotL2.pdf',
    'kuros2022deep': '2022Kuros_DeepQuantumNN.pdf',
    'lee2022faust': '2022Lee_SFUDAUncertaintyTSR.pdf',
    'cao2023ocsort': '2023Cao_OCSORTObservationCentricTracking.pdf',
    'farzipour2023local': '2023Farzipour_LocalVisionTransformer.pdf',
    'hu2023survey': '2023Hu_SurveySim2RealAutonomousDriving.pdf',
    'devos2023effectiveness': '2023DeVos_ISATruckDriversSimulator.pdf',
    'alhindawi2024evaluation': '2024AlHindawi_ACCInCARLASimulator.pdf',
    'alsiyeu2024enhancing': '2024Alsiyeu_AugmentationGTSRB.pdf',
    'chen2024yolots': '2024Chen_YOLOTSRealTime.pdf',
    'chen2024msgcyolo': '2024Chen_MSGCYOLO.pdf',
    'komisarenko2024improving': '2024Komisarenko_FocalLossTemperature.pdf',
    'liang2024tuning': '2024Liang_TuningFeedbackControllerGains.pdf',
    'chaman2025deep': None,
    'gao2025robust': '2025Gao_RobustTSRWeightedVoting.pdf',
    'ibrahim2025enhancing': '2025Ibrahim_EnhancedYOLOv8TSR.pdf',
    'lee2025adaptive': '2025Lee_AdaptivePIDLongitudinalTracking.pdf',
    'marcomini2025using': '2025Marcomini_ETS2VideoGameDetection.pdf',
    'sielemann2025synset': '2025Sielemann_SynsetSignsetGermany.pdf',
    'vieira2025comparing': '2025Vieira_PreprocessingTSR.pdf',
    'wang2025yolollts': '2025Wang_YOLOLLTSTrafficSign.pdf',
    'lazar2026multimodal': '2026Lazar_MultiModalTSRDualMotion.pdf',
    'urbinadominguez2026adastsr': '2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf',
    'weng2026multiresolution': '2026Weng_MultiResolutionLatencyAccuracy.pdf'
}

with open('literature/metadata.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

report_lines = []
match_count = 0
mismatch_count = 0
no_pdf_count = 0

for r in rows:
    cid = r['id']
    pdf_name = pdf_map.get(cid)
    title = r['judul']
    authors = r['penulis']
    year = r['tahun']
    venue = r['venue']
    doi = r['doi']
    url = r['url']
    status = r['status']

    if not pdf_name:
        no_pdf_count += 1
        report_lines.append(f"{cid} | TIDAK ADA PDF | Status: {status} | Title: {title[:40]}... | Authors: {authors[:30]}...")
        continue

    pdf_path = os.path.join('literature', 'pdf', pdf_name)
    if not os.path.exists(pdf_path):
        no_pdf_count += 1
        report_lines.append(f"{cid} | FILE NOT FOUND: {pdf_name}")
        continue

    doc = pymupdf.open(pdf_path)
    p1 = doc[0].get_text()

    # Check words of title
    tw = [w.lower() for w in re.sub(r'[^a-zA-Z0-9\s]', ' ', title).split() if len(w) > 3]
    tw_found = [w for w in tw if w in p1.lower()]
    ratio = len(tw_found) / max(len(tw), 1)

    # First author surname
    # Handle accents / umlauts
    import unicodedata
    def strip_accents(text):
        return ''.join(c for c in unicodedata.normalize('NFD', text) if unicodedata.category(c) != 'Mn')
    
    auth_clean = strip_accents(authors.lower())
    p1_clean = strip_accents(p1.lower())
    first_author = auth_clean.split()[0].replace(',', '')
    author_match = first_author in p1_clean

    year_match = year in p1

    if ratio >= 0.6 and author_match:
        verdict = "MATCH"
        match_count += 1
    else:
        verdict = "MISMATCH"
        mismatch_count += 1

    report_lines.append(f"{cid} | {verdict} | PDF: {pdf_name} | TitleRatio: {ratio:.2f} | Auth: {first_author} ({author_match}) | Year: {year} ({year_match})")

print(f"Summary: MATCH={match_count}, MISMATCH={mismatch_count}, NO_PDF={no_pdf_count}")
with open('literature/audit_metadata_summary.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(report_lines))
