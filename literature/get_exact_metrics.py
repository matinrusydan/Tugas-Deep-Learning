import fitz
import re

def inspect_numbers(pdf_name, title):
    doc = fitz.open(f'literature/pdf/{pdf_name}')
    text = '\n'.join([p.get_text() for p in doc])
    print(f"\n==================== {title} ({pdf_name}) ====================")
    # find lines with % or mAP or accuracy or FPS
    lines = [l.strip() for l in text.split('\n') if any(w in l.lower() for w in ['accuracy', 'map', 'f1', 'fps', 'ms', 'result', 'table'])]
    print("Sample metric lines:")
    for l in lines[:15]:
        print(" ", l)

inspect_numbers('2024Alsiyeu_AugmentationGTSRB.pdf', 'Alsiyeu 2024')
inspect_numbers('2024Chen_MSGCYOLO.pdf', 'Chen & Fan 2024 (MSGC-YOLO)')
inspect_numbers('2025Ibrahim_EnhancedYOLOv8TSR.pdf', 'Ibrahim 2025')
inspect_numbers('2023Farzipour_LocalVisionTransformer.pdf', 'Farzipour 2023')
inspect_numbers('2024Liang_TuningFeedbackControllerGains.pdf', 'Liang 2024')
inspect_numbers('2025Wang_YOLOLLTSTrafficSign.pdf', 'Wang 2025 (YOLO-LLTS)')
inspect_numbers('2025Lee_AdaptivePIDLongitudinalTracking.pdf', 'Lee & Oh 2025')
inspect_numbers('2025Vieira_PreprocessingTSR.pdf', 'Vieira 2025')
