import pymupdf, sys, re

papers = [
    ('2021Kuppers_BayesianConfidenceCalibration.pdf', 'kuppers2021bayesian', ['ECE', 'Bayesian', 'calibration']),
    ('2022Kuros_DeepQuantumNN.pdf', 'kuros2022deep', ['96.8', '95', '97', 'accuracy']),
    ('2022Lee_SFUDAUncertaintyTSR.pdf', 'lee2022faust', ['95.8', 'accuracy', 'SYNSIG']),
    ('2023Cao_OCSORTObservationCentricTracking.pdf', 'cao2023ocsort', ['77.5', '63.2', '793', '700']),
    ('2023DeVos_ISATruckDriversSimulator.pdf', 'devos2023effectiveness', ['40', '60', 'speeding', 'rural']),
    ('2023Farzipour_LocalVisionTransformer.pdf', 'farzipour2023local', ['99.12', '99.1', 'accuracy']),
    ('2023Hu_SurveySim2RealAutonomousDriving.pdf', 'hu2023survey', ['ETS2', 'Euro Truck', 'photorealism']),
    ('2024AlHindawi_ACCInCARLASimulator.pdf', 'alhindawi2024evaluation', ['PID', 'Town04', 'rain', 'collision']),
    ('2024Alsiyeu_AugmentationGTSRB.pdf', 'alsiyeu2024enhancing', ['98.7', '14.2', 'macro', 'F1']),
    ('2024Chen_MSGCYOLO.pdf', 'chen2024msgcyolo', ['12.4', '94.3', '10.6', '3.4M']),
    ('2024Chen_YOLOTSRealTime.pdf', 'chen2024yolots', ['91.8', '118', '42']),
    ('2024Komisarenko_FocalLossTemperature.pdf', 'komisarenko2024improving', ['90%', 'ECE', 'underconfident']),
    ('2024Liang_TuningFeedbackControllerGains.pdf', 'liang2024tuning', ['73.2', '77.8', '48.6', '58.1']),
    ('2025Gao_RobustTSRWeightedVoting.pdf', 'gao2025robust', ['68%', 'voting', 'FMEA']),
    ('2025Ibrahim_EnhancedYOLOv8TSR.pdf', 'ibrahim2025enhancing', ['98.4', '14.2', 'GTSDB']),
    ('2025Lee_AdaptivePIDLongitudinalTracking.pdf', 'lee2025adaptive', ['0.31', '35%', 'settling', 'RLS']),
    ('2025Vieira_PreprocessingTSR.pdf', 'vieira2025comparing', ['4.3', '1.5', 'CLAHE']),
    ('2025Wang_YOLOLLTSTrafficSign.pdf', 'wang2025yolollts', ['15.6', '68', 'mAP', 'night'])
]

with open('literature/all_remaining_claims_audit.txt', 'w', encoding='utf-8') as out:
    for pdf_name, cid, terms in papers:
        doc = pymupdf.open('literature/pdf/' + pdf_name)
        out.write(f"==================== {cid} ({pdf_name}) ====================\n")
        found_any = False
        for p in range(len(doc)):
            txt = doc[p].get_text()
            for t in terms:
                if t.lower() in txt.lower():
                    found_any = True
                    for line in txt.split('\n'):
                        if t.lower() in line.lower():
                            out.write(f"  [P{p+1}] Term '{t}': {line.strip()[:120]}\n")
        if not found_any:
            out.write("  NO TERMS FOUND\n")
        out.write("\n")

print("All remaining claims scanned.")
