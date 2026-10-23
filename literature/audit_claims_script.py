import fitz
import re
import os

pdf_dir = 'literature/pdf'

claims = [
    # (Paper ID, PDF file, Claimed Metric/Text, regex to search in PDF)
    ('kuppers2021bayesian', '2021Kuppers_BayesianConfidenceCalibration.pdf', 'ECE reduction, BCC', [r'ECE', r'BCC', r'Bayesian']),
    ('chen2022openpilot', '2022Chen_DevilsOfOpenpilotL2.pdf', 'Driving Score 82.4, latency 50 ms', [r'82\.4', r'50\s*ms', r'20\s*FPS', r'30\s*FPS', r'displacement']),
    ('kuros2022deep', '2022Kuros_DeepQuantumNN.pdf', 'Accuracy 95-97% or 96.80%', [r'96\.8', r'95', r'97', r'accuracy']),
    ('lee2022faust', '2022Lee_SFUDAUncertaintyTSR.pdf', 'Accuracy 95.80% on GTSRB', [r'95\.8', r'GTSRB', r'SYNSIG']),
    ('cao2023ocsort', '2023Cao_OCSORTObservationCentricTracking.pdf', 'HOTA 63.2, MOTA 77.5, >700 FPS', [r'63\.2', r'77\.5', r'700', r'HOTA', r'MOTA']),
    ('devos2023effectiveness', '2023DeVos_ISATruckDriversSimulator.pdf', '40-60% speeding reduction', [r'40', r'60', r'speeding', r'distance']),
    ('farzipour2023local', '2023Farzipour_LocalVisionTransformer.pdf', 'Accuracy 99.12% on GTSRB', [r'99\.12', r'accuracy']),
    ('hu2023survey', '2023Hu_SurveySim2RealAutonomousDriving.pdf', 'ETS2 mention, reality gap', [r'Euro Truck', r'ETS2', r'reality gap']),
    ('alhindawi2024evaluation', '2024AlHindawi_ACCInCARLASimulator.pdf', 'PID ACC in CARLA rain/dry', [r'PID', r'rain', r'dry', r'weather']),
    ('alsiyeu2024enhancing', '2024Alsiyeu_AugmentationGTSRB.pdf', 'Accuracy 98.70%, Macro F1 14.2% jump', [r'98\.7', r'14\.2', r'macro', r'F1']),
    ('chen2024yolots', '2024Chen_YOLOTSRealTime.pdf', 'mAP@0.5 91.80%, 118 FPS, 8.4 ms', [r'91\.8', r'118', r'8\.4', r'mAP']),
    ('chen2024msgcyolo', '2024Chen_MSGCYOLO.pdf', 'mAP@0.5 88.60% / 12.4% jump, 3.4M param, 94.3 FPS', [r'88\.6', r'12\.4', r'3\.4', r'94\.3', r'10\.6']),
    ('komisarenko2024improving', '2024Komisarenko_FocalLossTemperature.pdf', 'ECE reduction >90%', [r'90', r'ECE', r'temperature']),
    ('liang2024tuning', '2024Liang_TuningFeedbackControllerGains.pdf', 'Driving Score 73.2 to 77.8 and 48.6 to 58.1', [r'73\.2', r'77\.', r'48\.6', r'58\.1']),
    ('gao2025robust', '2025Gao_RobustTSRWeightedVoting.pdf', '68% reduction in critical errors', [r'68', r'critical', r'voting']),
    ('ibrahim2025enhancing', '2025Ibrahim_EnhancedYOLOv8TSR.pdf', 'mAP@0.5 98.40% GTSDB, 89.6% TT100K, 14.2 ms', [r'98\.4', r'89\.6', r'14\.2']),
    ('lee2025adaptive', '2025Lee_AdaptivePIDLongitudinalTracking.pdf', 'RMSE 0.31 km/h, 35% settling time reduction', [r'0\.31', r'35', r'settling', r'RMSE']),
    ('marcomini2025using', '2025Marcomini_ETS2VideoGameDetection.pdf', 'mAP 99.1% (99.16%) roadside view', [r'99\.16', r'roadside']),
    ('sielemann2025synset', '2025Sielemann_SynsetSignsetGermany.pdf', '18.4% drop vs Table II', [r'18\.4', r'87\.4', r'89\.4', r'77\.1', r'99\.9']),
    ('vieira2025comparing', '2025Vieira_PreprocessingTSR.pdf', '4.3% accuracy increase, <1.5 ms', [r'4\.3', r'1\.5', r'CLAHE']),
    ('wang2025yolollts', '2025Wang_YOLOLLTSTrafficSign.pdf', '15.6% mAP increase, 68 FPS, 14.7 ms', [r'15\.6', r'68', r'14\.7']),
    ('lazar2026multimodal', '2026Lazar_MultiModalTSRDualMotion.pdf', 'OMR 0.49%, 200m, 25m', [r'0\.49', r'200\s*m', r'25\s*m']),
    ('urbinadominguez2026adastsr', '2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf', '94.7% detection, 73% reduction in redundant alerts', [r'94\.7', r'73', r'redundant']),
    ('weng2026multiresolution', '2026Weng_MultiResolutionLatencyAccuracy.pdf', 'Driving Score 84.1, 100 ms, 50 ms', [r'84\.1', r'100', r'50\s*ms'])
]

with open('literature/claims_audit_full.txt', 'w', encoding='utf-8') as out:
    for pid, pdf_name, claim_summary, regexes in claims:
        out.write(f"\n==================================================\n")
        out.write(f"ID: {pid} | PDF: {pdf_name}\n")
        out.write(f"Claim: {claim_summary}\n")
        
        doc = fitz.open(os.path.join(pdf_dir, pdf_name))
        found_any = False
        for reg in regexes:
            matches = []
            for page_idx, page in enumerate(doc):
                text = page.get_text()
                for m in re.finditer(reg, text, re.I):
                    start = max(0, m.start() - 60)
                    end = min(len(text), m.end() + 60)
                    snippet = text[start:end].replace('\n', ' ').strip()
                    matches.append((page_idx + 1, snippet))
            if matches:
                found_any = True
                out.write(f"  [Regex: {reg}] Found {len(matches)} occurrences:\n")
                for p_num, snip in matches[:3]:
                    out.write(f"    P.{p_num}: \"{snip}\"\n")
            else:
                out.write(f"  [Regex: {reg}] NOT FOUND\n")

print("Full claims audit written to literature/claims_audit_full.txt")
