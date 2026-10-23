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

results = []

for r in rows:
    cid = r['id']
    pdf_file = pdf_map.get(cid)
    if not pdf_file:
        results.append({
            'id': cid,
            'status': 'TIDAK ADA PDF',
            'details': 'File tidak ada di disk (DOI 404 / paywalled / unverified)',
            'match': False
        })
        continue

    doc = pymupdf.open(os.path.join('literature/pdf', pdf_file))
    p1 = doc[0].get_text()

    # Extract first 15 lines of text
    lines = [l.strip() for l in p1.split('\n') if l.strip()]
    first_lines = " | ".join(lines[:6])

    results.append({
        'id': cid,
        'pdf_file': pdf_file,
        'meta_title': r['judul'],
        'meta_penulis': r['penulis'],
        'meta_tahun': r['tahun'],
        'meta_venue': r['venue'],
        'p1_sample': first_lines,
        'pages': len(doc)
    })

import json
with open('literature/metadata_p1_dump.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"Dumped p1 info for {len(results)} items.")
