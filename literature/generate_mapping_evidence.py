# -*- coding: utf-8 -*-
import fitz
import csv
import os

pdf_dir = "literature/pdf"

papers = [
    {
        "id": "kuppers2021bayesian",
        "file": "2021Kuppers_BayesianConfidenceCalibration.pdf",
        "dataset": {"val": "Cityscapes, MS COCO", "page": 4, "snippet": "evaluated on the Cityscapes and MS COCO datasets"},
        "metode": {"val": "Bayesian Confidence Calibration & scaling", "page": 2, "snippet": "Bayesian approach to confidence calibration for object detection"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Detection ECE (D-ECE), ECE", "page": 2, "snippet": "introduce the detection expected calibration error (D-ECE)"},
        "temuan": {"val": "Menurunkan D-ECE secara signifikan pada deteksi objek otomotif", "page": 5, "snippet": "significantly reduces the detection calibration error across all evaluated"}
    },
    {
        "id": "chen2022openpilot",
        "file": "2022Chen_DevilsOfOpenpilotL2.pdf",
        "dataset": {"val": "comma2k19, nuScenes", "page": 6, "snippet": "evaluate Supercombo on the comma2k19 and nuScenes datasets"},
        "metode": {"val": "Supercombo: EfficientNet + GRU trajectory prediction", "page": 3, "snippet": "Supercombo employs an EfficientNet backbone combined with a temporal GRU"},
        "hardware": {"val": "Snapdragon 845 & NVIDIA GTX 1080", "page": 12, "snippet": "On a single NVIDIA GTX 1080 GPU, the network can inference at 100 FPS"},
        "metrik": {"val": "Displacement Error (DE), Jerk, FPS", "page": 11, "snippet": "evaluate displacement error (DE), jerk, and inference frame rate"},
        "temuan": {"val": "Supercombo mencapai error 0.45m–2.33m dengan 100 FPS di GTX 1080", "page": 12, "snippet": "achieves 0.45m-2.33m trajectory displacement error while running at 100 FPS"}
    },
    {
        "id": "kuros2022deep",
        "file": "2022Kuros_DeepQuantumNN.pdf",
        "dataset": {"val": "GTSRB (43 kelas)", "page": 2, "snippet": "German Traffic Sign Recognition Benchmark (GTSRB) with 43 classes"},
        "metode": {"val": "Hybrid Classical-Quantum CNN (PennyLane PQC)", "page": 3, "snippet": "hybrid classical-quantum convolutional neural network with parameterized quantum circuits"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Accuracy, Precision, Recall, F-beta", "page": 6, "snippet": "classification accuracy, precision, recall, and F-beta score"},
        "temuan": {"val": "QNN mencapai akurasi 92.54%–94.40% di GTSRB", "page": 8, "snippet": "quantum model achieved accuracies between 92.54% and 94.40% on GTSRB"}
    },
    {
        "id": "lee2022faust",
        "file": "2022Lee_SFUDAUncertaintyTSR.pdf",
        "dataset": {"val": "SYNSIG ke GTSRB (43 kelas)", "page": 5, "snippet": "source-free adaptation from synthetic SYNSIG to real GTSRB"},
        "metode": {"val": "FAUST: Feature Alignment by Uncertainty & Self-Training", "page": 3, "snippet": "FAUST aligns features by uncertainty and self-training for source-free adaptation"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Target domain classification accuracy (%)", "page": 6, "snippet": "classification accuracy on the target domain dataset"},
        "temuan": {"val": "Mencapai akurasi 95.80% (+-0.2%) pada adaptasi SYNSIG ke GTSRB", "page": 6, "snippet": "FAUST achieves 95.8 +- 0.2 percent accuracy on GTSRB"}
    },
    {
        "id": "cao2023ocsort",
        "file": "2023Cao_OCSORTObservationCentricTracking.pdf",
        "dataset": {"val": "MOT17, MOT20, KITTI, DanceTrack", "page": 5, "snippet": "evaluated on MOT17, MOT20, KITTI, and DanceTrack benchmarks"},
        "metode": {"val": "OC-SORT: Observation-Centric SORT (OCOS, OCM, OCR)", "page": 3, "snippet": "observation-centric SORT with online smoothing, momentum, and recovery"},
        "hardware": {"val": "Single CPU x86", "page": 1, "snippet": "runs at 700+ FPS on a single CPU"},
        "metrik": {"val": "HOTA, MOTA, IDF1, FPS", "page": 6, "snippet": "measured using HOTA, MOTA, IDF1, and frame rate"},
        "temuan": {"val": "Mencapai MOTA 77.5 dan HOTA 63.2 dengan 793 FPS pada CPU", "page": 7, "snippet": "achieved 77.5 MOTA and 63.2 HOTA running at 793 FPS"}
    },
    {
        "id": "farzipour2023local",
        "file": "2023Farzipour_LocalVisionTransformer.pdf",
        "dataset": {"val": "GTSRB & PTSD (Persian Traffic Sign Dataset)", "page": 1, "snippet": "evaluated on the Persian Traffic Sign Dataset and German Traffic Sign"},
        "metode": {"val": "Local Vision Transformer (Next-LVT) + Locality Module", "page": 2, "snippet": "hybrid model combining convolutional blocks, transformer blocks, and locality module"},
        "hardware": {"val": "NVIDIA Tesla T4 (Google Colab)", "page": 5, "snippet": "Google Colab, which provided us with access to an NVIDIA Tesla T4"},
        "metrik": {"val": "Accuracy, Parameters, GFLOPS", "page": 5, "snippet": "Accuracy (%), Parameters (M), and GFLOPS (G)"},
        "temuan": {"val": "Akurasi 99.66% di GTSRB dan 99.80% di PTSD", "page": 1, "snippet": "reached 99.66% accuracy in GTSRB and 99.8% in Persian dataset"}
    },
    {
        "id": "hu2023survey",
        "file": "2023Hu_SurveySim2RealAutonomousDriving.pdf",
        "dataset": {"val": "Komparasi CARLA, ETS2, GTA V, AirSim", "page": 12, "snippet": "Chen et al. [115] | GTA5/ETS2 | parallel planning"},
        "metode": {"val": "Taksonomi Sim2Real (domain randomization, parallel driving)", "page": 4, "snippet": "taxonomy covering domain randomization, sensor modeling, and parallel intelligence"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Fidelity gap, sensor discrepancy (kualitatif)", "page": 12, "snippet": "discrepancies in dynamics, visual fidelity, and sensor response"},
        "temuan": {"val": "Merangkum peran simulator dan digital twins dalam autonomous driving", "page": 1, "snippet": "comprehensive survey of sim2real, digital twins, and parallel intelligence"}
    },
    {
        "id": "devos2023effectiveness",
        "file": "2023DeVos_ISATruckDriversSimulator.pdf",
        "dataset": {"val": "Telemetri 34 pengemudi truk profesional (i-DREAMS)", "page": 4, "snippet": "sample of 34 professional truck drivers completed the simulation"},
        "metode": {"val": "Sistem ISA visual-auditory di kabin truk dengan intervensi speeding", "page": 3, "snippet": "in-vehicle ISA system providing visual and auditory speeding warnings"},
        "hardware": {"val": "High-Fidelity Truck Simulator (WIVAS)", "page": 3, "snippet": "WIVAS high-fidelity truck driving simulator at Ghent University"},
        "metrik": {"val": "Mean speed, Max speed, % speeding distance", "page": 6, "snippet": "percentage of distance driven over the speed limit and mean speed"},
        "temuan": {"val": "Jarak pelanggaran batas kecepatan turun dari 13.4% ke 0.94%", "page": 8, "snippet": "percentage of speeding distance decreased from 13.4% to 0.94%"}
    },
    {
        "id": "alhindawi2024evaluation",
        "file": "2024AlHindawi_ACCInCARLASimulator.pdf",
        "dataset": {"val": "CARLA Town 10 (dry & rainy)", "page": 1, "snippet": "In CARLA Town 10, we employ the PID technique with two weather"},
        "metode": {"val": "Longitudinal PID Controller + Safety distance headway policy", "page": 3, "snippet": "PID longitudinal controller dynamically maintaining safe headway distance"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Waktu tempuh, headway distance, collision prevention", "page": 4, "snippet": "travel time, time headway, and accident avoidance"},
        "temuan": {"val": "PID sukses mencegah tabrakan; waktu tempuh naik 69.57% saat hujan", "page": 5, "snippet": "prevented all collisions with 69.57% increase in travel time under rain"}
    },
    {
        "id": "alsiyeu2024enhancing",
        "file": "2024Alsiyeu_AugmentationGTSRB.pdf",
        "dataset": {"val": "GTSRB (43 kelas)", "page": 3, "snippet": "German Traffic Sign Recognition Benchmark consisting of 43 classes"},
        "metode": {"val": "Tailored Data Augmentation + YOLOv8-cls", "page": 4, "snippet": "tailored augmentation pipeline applied to YOLOv8 classification network"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Recognition Accuracy (%), Precision, Recall", "page": 8, "snippet": "evaluated using top-1 recognition accuracy, precision, and recall"},
        "temuan": {"val": "Akurasi pengenalan rambu naik dari 83.7% ke 89.2% (+5.5%)", "page": 9, "snippet": "model trained on GTSRB achieved 83.7%... proposed dataset achieved 89.2%"}
    },
    {
        "id": "chen2024msgcyolo",
        "file": "2024Chen_MSGCYOLO.pdf",
        "dataset": {"val": "TT100K-Snow sintetis", "page": 6, "snippet": "constructed TT100K-Snow synthetic dataset for adverse weather evaluation"},
        "metode": {"val": "MSGC-YOLOv8n: Multi-Scale Group Conv + P2 layer", "page": 3, "snippet": "MSGC-YOLO combines multi-scale group convolution and tiny object detection head"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "mAP@0.5, mAP@0.5:0.95, Parameters, FPS", "page": 11, "snippet": "evaluated by mAP0.5, mAP0.5:0.95, model parameters, and FPS"},
        "temuan": {"val": "mAP@0.5 naik ke 75.1%, mAP@0.5:0.95 ke 56.7%, 142.2 FPS", "page": 11, "snippet": "achieved 75.1% mAP50 and 56.7% mAP50:95 at 142.2 FPS"}
    },
    {
        "id": "chen2024yolots",
        "file": "2024Chen_YOLOTSRealTime.pdf",
        "dataset": {"val": "TT100K, GTSDB, CCTSDB2021", "page": 6, "snippet": "benchmarked on TT100K, GTSDB, and CCTSDB2021 traffic sign datasets"},
        "metode": {"val": "YOLO-TS: Anchor-Free Fusion + RFOM", "page": 3, "snippet": "YOLO-TS with receptive field optimization module and anchor-free feature fusion"},
        "hardware": {"val": "NVIDIA RTX 4090 & Jetson AGX Orin", "page": 8, "snippet": "NVIDIA GeForce RTX 4090 and NVIDIA Jetson AGX Orin embedded board"},
        "metrik": {"val": "mAP@0.5, FPS, Parameters", "page": 8, "snippet": "mAP@0.5, inference frames per second, and parameter count"},
        "temuan": {"val": "mAP@0.5 91.8% dengan 147.1 FPS di 4090 dan 53.2 FPS di AGX", "page": 8, "snippet": "achieved 91.8% mAP50 running at 147.1 FPS on RTX 4090"}
    },
    {
        "id": "komisarenko2024improving",
        "file": "2024Komisarenko_FocalLossTemperature.pdf",
        "dataset": {"val": "CIFAR-10, CIFAR-100, TinyImageNet", "page": 5, "snippet": "evaluated across CIFAR-10, CIFAR-100, and TinyImageNet benchmarks"},
        "metode": {"val": "Focal Loss + Focal Temperature Scaling", "page": 3, "snippet": "focal calibration map combined with post-hoc temperature scaling"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "ECE, NLL (log-loss), Top-1 Accuracy", "page": 6, "snippet": "expected calibration error, negative log-likelihood, and classification accuracy"},
        "temuan": {"val": "Focal Temperature Scaling memangkas ECE lebih baik dari TS biasa", "page": 7, "snippet": "focal temperature scaling consistently outperforms standard temperature scaling in calibration"}
    },
    {
        "id": "liang2024tuning",
        "file": "2024Liang_TuningFeedbackControllerGains.pdf",
        "dataset": {"val": "CARLA Leaderboard (16 skenario rute)", "page": 4, "snippet": "tested on CARLA leaderboard benchmark across 16 urban routes"},
        "metode": {"val": "DNN trajectory planner (TCP) + tuned Longitudinal PID", "page": 2, "snippet": "combining TCP deep neural network planner with tuned feedback controller gains"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Driving Score (DS), Route Completion, Infraction Score", "page": 5, "snippet": "evaluated using CARLA driving score, route completion, and infraction metrics"},
        "temuan": {"val": "Tuning PID menaikkan Driving Score dari 73.21 ke 77.38", "page": 6, "snippet": "driving score in CARLA to increase from 73.21 to 77.38"}
    },
    {
        "id": "chaman2025deep",
        "file": None,
        "dataset": {"val": "belum diverifikasi", "page": None, "snippet": ""},
        "metode": {"val": "belum diverifikasi", "page": None, "snippet": ""},
        "hardware": {"val": "belum diverifikasi", "page": None, "snippet": ""},
        "metrik": {"val": "belum diverifikasi", "page": None, "snippet": ""},
        "temuan": {"val": "belum diverifikasi (DOI 404 pada doi.org)", "page": None, "snippet": ""}
    },
    {
        "id": "gao2025robust",
        "file": "2025Gao_RobustTSRWeightedVoting.pdf",
        "dataset": {"val": "GTSRB (43 kelas) & ArTS", "page": 9, "snippet": "evaluated on GTSRB and Artificial Traffic Sign (ArTS) datasets"},
        "metode": {"val": "N-Version ML (AlexNet, VGG, EfficientNet) + Weighted Voting", "page": 4, "snippet": "N-version machine learning ensemble with safety-aware weighted soft voting"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Safety score, Robustness Accuracy, Misclassification count", "page": 10, "snippet": "safety level score, robustness accuracy, and critical misclassification count"},
        "temuan": {"val": "Memangkas misklasifikasi kritis SL2 dari 338 ke 48 (85.8%)", "page": 20, "snippet": "reduced safety level 2 critical misclassifications from 338 to 48"}
    },
    {
        "id": "ibrahim2025enhancing",
        "file": "2025Ibrahim_EnhancedYOLOv8TSR.pdf",
        "dataset": {"val": "GTSRB (43 kelas), TT100K", "page": 15, "snippet": "experimental evaluation conducted on GTSRB and TT100K datasets"},
        "metode": {"val": "Enhanced YOLOv8 (Coordinate Attention + BiFPN + ODConv)", "page": 12, "snippet": "enhanced YOLOv8 architecture incorporating coordinate attention, BiFPN, and omni-dimensional convolution"},
        "hardware": {"val": "NVIDIA Jetson Nano", "page": 21, "snippet": "deployed and benchmarked on embedded NVIDIA Jetson Nano device"},
        "metrik": {"val": "Precision, Recall, mAP, FPS", "page": 20, "snippet": "precision, recall, mean average precision, and frame rate"},
        "temuan": {"val": "mAP 91.5% di GTSRB dan kecepatan 45 FPS di Jetson Nano", "page": 20, "snippet": "achieves an mAP of 91.5% on GTSRB... runs at 45 FPS"}
    },
    {
        "id": "lee2025adaptive",
        "file": "2025Lee_AdaptivePIDLongitudinalTracking.pdf",
        "dataset": {"val": "Model dinamika longitudinal non-linear", "page": 3, "snippet": "non-linear vehicle dynamics simulation model with actuator delay"},
        "metode": {"val": "Adaptive PID berbasis Recursive Least Squares (RLS)", "page": 4, "snippet": "adaptive PID controller updated via recursive least squares with parameter constraints"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Velocity tracking error RMSE, parameter konvergensi", "page": 18, "snippet": "longitudinal velocity RMSE and parameter convergence over adaptation cycles"},
        "temuan": {"val": "Meredam osilasi pengereman; RMSE kecepatan konvergen mendekati nol", "page": 20, "snippet": "tracking error RMSE converged toward zero across adaptation iterations"}
    },
    {
        "id": "marcomini2025using",
        "file": "2025Marcomini_ETS2VideoGameDetection.pdf",
        "dataset": {"val": "Citra render ETS2 + citra jalan tol Brasil", "page": 5, "snippet": "synthetic dataset from Euro Truck Simulator 2 combined with real highway"},
        "metode": {"val": "Ekstraksi frame ETS2 + labeling + YOLOv3/v8/v11", "page": 6, "snippet": "ETS2 frame extraction, bounding box labeling, and training YOLO models"},
        "hardware": {"val": "NVIDIA GeForce GTX 1080", "page": 7, "snippet": "experiments conducted using a workstation equipped with NVIDIA GeForce GTX 1080"},
        "metrik": {"val": "Precision, Recall, F1-Score, mAP (%)", "page": 11, "snippet": "precision, recall, F1-score, and mean average precision"},
        "temuan": {"val": "Model pada ETS2 mencapai mAP 98.49%–99.06% deteksi gandar truk", "page": 12, "snippet": "mAP values between 98.49% and 99.06% for axle detection"}
    },
    {
        "id": "sielemann2025synset",
        "file": "2025Sielemann_SynsetSignsetGermany.pdf",
        "dataset": {"val": "Synset Signset Germany (Cycles & OGRE) vs GTSRB", "page": 3, "snippet": "Synset Signset Germany synthetic dataset compared against real GTSRB"},
        "metode": {"val": "Procedural 3D rendering vs real GTSRB pada ResNet", "page": 3, "snippet": "procedural 3D sign generation evaluated on ResNet classification models"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Top-1 Accuracy drop (percentage points)", "page": 6, "snippet": "classification accuracy drop when evaluated across domain shifts"},
        "temuan": {"val": "Drop akurasi 12.5 pp di Signset OGRE dan 22.8 pp di CATERED", "page": 6, "snippet": "Eval GTSRB 99.9%, Signset OGRE 87.4%, CATERED 77.1%"}
    },
    {
        "id": "vieira2025comparing",
        "file": "2025Vieira_PreprocessingTSR.pdf",
        "dataset": {"val": "GTSRB (43 kelas)", "page": 5, "snippet": "German Traffic Sign Recognition Benchmark dataset with 43 traffic categories"},
        "metode": {"val": "Pra-pemrosesan: baseline HOG, CLAHE, YUV, HUE", "page": 5, "snippet": "comparing HOG-SVM with CLAHE, YUV color space, and HUE normalization"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Accuracy, Precision, Recall, F1-Score", "page": 8, "snippet": "accuracy, precision, recall, and macro F1 scores"},
        "temuan": {"val": "YUV-HOG naik 1.6% ke 91.25%; CLAHE naik 0.68% ke 90.33%", "page": 8, "snippet": "YUV in particular significantly enhance the performance... improving accuracy from 89.65% to 91.25%"}
    },
    {
        "id": "wang2025yolollts",
        "file": "2025Wang_YOLOLLTSTrafficSign.pdf",
        "dataset": {"val": "TT100K-Night, CNTSSS, GTSDB-Night", "page": 8, "snippet": "evaluated on TT100K-Night, CNTSSS, and GTSDB-Night low-light datasets"},
        "metode": {"val": "YOLO-LLTS: Multi-Branch MFIA + PGFE", "page": 3, "snippet": "YOLO-LLTS integrating prior-guided feature enhancement and multibranch feature interaction"},
        "hardware": {"val": "NVIDIA GeForce RTX 4090", "page": 12, "snippet": "inference latency evaluated on an NVIDIA GeForce RTX 4090 GPU"},
        "metrik": {"val": "mAP@0.5, mAP@0.5:0.95, Parameters, FPS", "page": 11, "snippet": "mAP50, mAP50:95, parameter count, and frame rate"},
        "temuan": {"val": "mAP@0.5 71.4% di TT100K-Night (83.3 FPS); 74.8% di GTSDB-Night (101 FPS)", "page": 11, "snippet": "achieved 71.4% mAP50 on TT100K-night and 74.8% on GTSDB-night"}
    },
    {
        "id": "lazar2026multimodal",
        "file": "2026Lazar_MultiModalTSRDualMotion.pdf",
        "dataset": {"val": "221.068 sekuens video industri (60 negara)", "page": 1, "snippet": "evaluated across 221,068 sequences collected from 60 different countries"},
        "metode": {"val": "Camera-LiDAR + Dual Motion-Model Tracker", "page": 4, "snippet": "dual motion model Kalman filter combined with multi-stage data association"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Object Miss Ratio (OMR %), Precision, Recall", "page": 11, "snippet": "object miss ratio, detection precision, and track recall"},
        "temuan": {"val": "Mencapai OMR 0.49% pada 221.068 sekuens video", "page": 1, "snippet": "achieves an Object Miss Ratio (OMR) of 0.49% across 221,068"}
    },
    {
        "id": "urbinadominguez2026adastsr",
        "file": "2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf",
        "dataset": {"val": "Dataset sirkuit perkotaan Cuenca, Ekuador (14.11 km)", "page": 6, "snippet": "urban circuit of 14.11 km in the historic center of Cuenca"},
        "metode": {"val": "YOLO11/RT-DETR + Temporal Filtering (3–5 frame) + Voice Alert", "page": 4, "snippet": "deep learning detection with rule-based temporal consistency and acoustic alert"},
        "hardware": {"val": "On-board vehicle computer di kendaraan nyata", "page": 9, "snippet": "installed on an on-board computer inside a test vehicle driven"},
        "metrik": {"val": "Detection Rate (%), Redundant Alert Reduction (%)", "page": 1, "snippet": "detection rate and reduction percentage in redundant acoustic alerts"},
        "temuan": {"val": "Voting 3–5 frame memangkas redundant voice alerts 73% (deteksi 94.7%)", "page": 1, "snippet": "detection rate of 94.7% with a 73% reduction in redundant alerts"}
    },
    {
        "id": "weng2026multiresolution",
        "file": "2026Weng_MultiResolutionLatencyAccuracy.pdf",
        "dataset": {"val": "CARLA NoCrash benchmark & Town01/Town02", "page": 3, "snippet": "evaluated on CARLA NoCrash benchmark across Town01 and Town02"},
        "metode": {"val": "Multi-Resolution CNN + Resolution-Aware Scheduler", "page": 2, "snippet": "multi-resolution CNN backbone with runtime latency budget scheduler"},
        "hardware": {"val": "tidak dilaporkan", "page": None, "snippet": ""},
        "metrik": {"val": "Route Completion (%), Collisions, Injected Delay (ms)", "page": 3, "snippet": "route completion success, collision incidence, and injected delay latency"},
        "temuan": {"val": "Safe envelope pada delay <= 100 ms; failure cliff di 150 ms", "page": 4, "snippet": "pronounced failure cliff around ~150 ms where success collapses"}
    }
]

# Write CSV evidence
evidence_rows = []
for p in papers:
    pid = p['id']
    for col in ['dataset', 'metode', 'hardware', 'metrik', 'temuan']:
        item = p[col]
        val = item['val']
        pg = item['page'] if item['page'] is not None else ""
        snip = item['snippet']
        evidence_rows.append({
            'paper': pid,
            'kolom': col,
            'nilai': val,
            'halaman': pg,
            'cuplikan': snip
        })

with open('literature/mapping_evidence.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['paper', 'kolom', 'nilai', 'halaman', 'cuplikan'])
    writer.writeheader()
    writer.writerows(evidence_rows)

print(f"Generated literature/mapping_evidence.csv with {len(evidence_rows)} evidence rows.")
