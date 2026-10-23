import pymupdf, sys, re

def search_pdf(pdf_name, terms, max_results=3):
    path = 'literature/pdf/' + pdf_name
    doc = pymupdf.open(path)
    hits = []
    for page_idx in range(len(doc)):
        text = doc[page_idx].get_text()
        for t in terms:
            matches = list(re.finditer(re.escape(t), text, re.IGNORECASE))
            for m in matches:
                start = max(0, m.start() - 100)
                end = min(len(text), m.end() + 100)
                snippet = text[start:end].replace('\n', ' ')
                hits.append((page_idx + 1, t, snippet))
                if len(hits) >= max_results:
                    return hits
    return hits

claims_to_check = [
    ('2021Kuppers_BayesianConfidenceCalibration.pdf', ['Bayesian', 'ECE', 'calibration error', 'Brier']),
    ('2022Chen_DevilsOfOpenpilotL2.pdf', ['82.', 'latency', '50 ms', 'displacement', 'FPS', '20 FPS', '30 FPS']),
    ('2022Kuros_DeepQuantumNN.pdf', ['96.8', '95', '97', 'PennyLane', 'accuracy']),
    ('2022Lee_SFUDAUncertaintyTSR.pdf', ['95.8', 'SYNSIG', 'FAUST']),
    ('2023Cao_OCSORTObservationCentricTracking.pdf', ['77.5', '63.2', '700', '793', 'FPS']),
    ('2023DeVos_ISATruckDriversSimulator.pdf', ['40', '60%', 'speeding', 'rural', 'motorway']),
    ('2023Farzipour_LocalVisionTransformer.pdf', ['99.12', '99.1', 'LVT', 'transformer']),
    ('2023Hu_SurveySim2RealAutonomousDriving.pdf', ['ETS2', 'Euro Truck', 'photorealism', 'CARLA']),
    ('2024AlHindawi_ACCInCARLASimulator.pdf', ['PID', 'rain', 'Town04', 'collision', 'headway']),
    ('2024Alsiyeu_AugmentationGTSRB.pdf', ['98.7', '14.2', 'macro', 'F1', 'imbalance']),
    ('2024Chen_MSGCYOLO.pdf', ['12.4', '94.3', '10.6', '3.4M', 'snow']),
    ('2024Chen_YOLOTSRealTime.pdf', ['91.8', '118', '42', 'TT100K', 'RFOM']),
    ('2024Komisarenko_FocalLossTemperature.pdf', ['90%', 'ECE', 'underconfident', 'temperature scaling']),
    ('2024Liang_TuningFeedbackControllerGains.pdf', ['73.2', '77.8', '48.6', '58.1', 'TCP']),
    ('2025Gao_RobustTSRWeightedVoting.pdf', ['68%', 'FMEA', 'safety', 'voting']),
    ('2025Ibrahim_EnhancedYOLOv8TSR.pdf', ['98.4', '14.2', 'GTSDB', 'ODConv']),
    ('2025Lee_AdaptivePIDLongitudinalTracking.pdf', ['0.31', '35%', 'RLS', 'settling', 'overshoot']),
    ('2025Marcomini_ETS2VideoGameDetection.pdf', ['99.1', 'axle', 'side', 'roadside', 'cockpit', 'cabin']),
    ('2025Sielemann_SynsetSignsetGermany.pdf', ['18.4', '87.4', '77.1', '99.9', 'drop', 'Table II']),
    ('2025Vieira_PreprocessingTSR.pdf', ['4.3', '1.5', 'CLAHE', 'HOG']),
    ('2025Wang_YOLOLLTSTrafficSign.pdf', ['15.6', '68', 'mAP', 'night', 'YOLO-LLTS', 'Lin']),
    ('2026Lazar_MultiModalTSRDualMotion.pdf', ['0.49', 'OMR', 'dual motion', 'perspective', '25']),
    ('2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf', ['94.7', '73%', 'redundant', 'alert', 'false alarm']),
    ('2026Weng_MultiResolutionLatencyAccuracy.pdf', ['84.1', '50 ms', '100 ms', '150 ms', 'collision', 'tradeoff'])
]

with open('literature/claims_verification_deep.txt', 'w', encoding='utf-8') as out:
    for pdf_name, terms in claims_to_check:
        out.write(f"=== CHECKING {pdf_name} ===\n")
        hits = search_pdf(pdf_name, terms, max_results=5)
        for page, term, snippet in hits:
            out.write(f"  [Page {page}] Term '{term}': {snippet}\n")
        out.write("\n")

print("Deep verification search complete. Saved to literature/claims_verification_deep.txt")
