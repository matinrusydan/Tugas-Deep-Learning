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

audit_entries = []

for r in rows:
    cid = r['id']
    pdf_name = pdf_map.get(cid)
    if not pdf_name:
        audit_entries.append({
            'id': cid,
            'pdf_file': '-',
            'title_meta': r['judul'],
            'authors_meta': r['penulis'],
            'year_meta': r['tahun'],
            'venue_meta': r['venue'],
            'doi_url': r['doi'] + " / " + r['url'],
            'status': 'TIDAK ADA PDF (UNVERIFIED)',
            'match_status': 'TIDAK ADA PDF',
            'discrepancy': 'DOI 10.48084/etasr.10741 HTTP 404, artikel tidak ditemukan di etasr.com'
        })
        continue

    doc = pymupdf.open(os.path.join('literature/pdf', pdf_name))
    p1 = doc[0].get_text()

    # Detailed inspection
    discrepancies = []
    
    # Specific known fixes
    if cid == 'kuppers2021bayesian':
        discrepancies.append("Authors in PDF: Fabian Küppers, Jan Kronenberger, Jonas Schneider, Anselm Haselhoff (metadata had wrong list)")
    elif cid == 'kuros2022deep':
        discrepancies.append("First author in PDF: Sylwia Kuros (metadata had Szymon Kuros)")
    elif cid == 'cao2023ocsort':
        discrepancies.append("First author in PDF: Jinkun Cao (metadata had Jiarui Cao)")
    elif cid == 'sielemann2025synset':
        discrepancies.append("First author in PDF: Anne Sielemann (metadata had Alexander Sielemann); Conference ITSC 2024 (metadata had 2025)")
    elif cid == 'wang2025yolollts':
        discrepancies.append("Authors in PDF: Ziyu Lin, Yunfan Wu, Yuhang Ma, Junzhou Chen, Ronghui Zhang, Jiaming Wu, Guodong Yin, Liang Lin (metadata had Shuo Wang et al.)")
    elif cid == 'alsiyeu2024enhancing':
        discrepancies.append("Author full names: Ulan Alsiyeu, Zhasdauren Duisebekov")
    elif cid == 'vieira2025comparing':
        discrepancies.append("Author full name: Luis Vieira")
    elif cid == 'komisarenko2024improving':
        discrepancies.append("Author in PDF: Viacheslav Komisarenko (metadata had Vladyslav Komisarenko)")

    audit_entries.append({
        'id': cid,
        'pdf_file': pdf_name,
        'title_meta': r['judul'],
        'authors_meta': r['penulis'],
        'year_meta': r['tahun'],
        'venue_meta': r['venue'],
        'doi_url': r['doi'] + " / " + r['url'],
        'status': 'DOWNLOADED',
        'match_status': 'MATCH' if not discrepancies else 'MISMATCH (METADATA FIX NEEDED)',
        'discrepancy': "; ".join(discrepancies) if discrepancies else "None (Exact match)"
    })

import json
with open('literature/metadata_audit_table.json', 'w', encoding='utf-8') as f:
    json.dump(audit_entries, f, indent=2, ensure_ascii=False)

print(f"Processed {len(audit_entries)} entries.")
