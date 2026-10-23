import os, csv, sys, re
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

doi_results = []

for r in rows:
    cid = r['id']
    meta_doi = r['doi']
    meta_url = r['url']
    pdf_name = pdf_map.get(cid)
    
    if not pdf_name:
        doi_results.append({
            'id': cid,
            'meta_doi': meta_doi,
            'pdf_doi': 'NO PDF',
            'status': 'DOI 404 (UNVERIFIED)'
        })
        continue

    doc = pymupdf.open('literature/pdf/' + pdf_name)
    # Search first 2 pages
    txt = doc[0].get_text() + "\n" + (doc[1].get_text() if len(doc) > 1 else "")
    
    # regex for doi or arxiv
    dois = re.findall(r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+', txt)
    arxivs = re.findall(r'arXiv:\s*(\d{4}\.\d{4,5}(?:v\d+)?)', txt, re.IGNORECASE)

    doi_found = dois[0] if dois else (f"arXiv:{arxivs[0]}" if arxivs else "NOT_FOUND_IN_P1_P2")
    doi_results.append({
        'id': cid,
        'pdf_file': pdf_name,
        'meta_doi': meta_doi,
        'meta_url': meta_url,
        'pdf_identifiers': doi_found,
        'all_dois': list(set(dois))[:2],
        'all_arxiv': list(set(arxivs))[:2]
    })

with open('literature/doi_check_summary.txt', 'w', encoding='utf-8') as out:
    for item in doi_results:
        out.write(str(item) + "\n")

print("DOI check finished. Saved to literature/doi_check_summary.txt")
