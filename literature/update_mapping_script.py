mapping_content = """# Pemetaan Literatur (Literature Mapping) 2021–2026 (Terkoreksi & Tervalidasi)
## Sistem ADAS Berbasis Simulator (ETS2 + GTSRB)

Dokumen ini memuat sintesis analitis dan pemetaan komprehensif dari 25 paper ilmiah terverifikasi (rentang publikasi 2021–2026) yang relevan dengan pengembangan sistem ADAS eksternal berbasis simulator (*simulator-in-the-loop*). Dokumen ini telah diaudit dan diperbarui pada **Fase 4.5** untuk mengoreksi angka metrik, nama penulis, serta interpretasi konteks agar sepenuhnya selaras dengan teks asli file PDF rujukan di `literature/pdf/`. Aspek yang tidak dilaporkan oleh penulis ditandai secara eksplisit sebagai *"tidak dilaporkan"*.

---

## 1. Literature Matrix (Matriks Literatur)

Tabel berikut menyajikan dekonstruksi sistematis terhadap 25 paper rujukan berdasarkan 8 parameter esensial:

| No | ID & Sitasi | Klaster | Tujuan Penelitian | Dataset | Metode / Arsitektur | Simulator / Lingkungan | Metrik Evaluasi | Hasil Utama (Tervalidasi PDF) | Keterbatasan (Sesuai Naskah Paper) |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `kuppers2021bayesian`<br>(Küppers et al., 2021) | **A** | Mengatasi miskalibrasi probabilitas dan memodelkan ketidakpastian epistemik pada persepsi visual otomotif | Cityscapes, MS COCO | Bayesian Confidence Calibration (BCC) dengan MC dropout & prior Gaussian | Offline benchmark deteksi objek | D-ECE (Detection ECE), PICP, MPIW | Menurunkan D-ECE secara signifikan pada deteksi objek otomotif tanpa mengorbankan ketepatan deteksi | Komputasi sampling Bayesian menambah beban inferensi dibanding kalibrasi skalar tunggal |
| 2 | `chen2022openpilot`<br>(Chen et al., 2022) | **E** | Membedah dan mengevaluasi sistem ADAS Level 2 open-source (openpilot) pada perangkat tunggal hemat daya | comma2k19, nuScenes | End-to-end Supercombo (EfficientNet backbone + GRU temporal trajectory prediction) | CARLA simulator & edge test | Displacement error (DE in meters), AP@threshold, Jerk | Supercombo mencapai error trajectory 0.45m–2.33m pada comma2k19 dengan kecepatan 100 FPS di GTX 1080 | Sangat rentan terhadap distribution drift cuaca buruk; fitur persepsi sulit diisolasi karena monolitik |
| 3 | `kuros2022deep`<br>(Kuros & Kryjak, 2022) | **A** | Menguji arsitektur hybrid deep learning klasik dan Quantum Neural Networks (QCNN) untuk klasifikasi rambu jalan | GTSRB (43 kelas) | Hybrid Classical-Quantum CNN (Parameterized Quantum Circuit via PennyLane) | Simulasi sirkuit kuantum CPU | Top-1 Accuracy, Precision, Recall, F-beta | QNN mencapai akurasi 92.54%–94.40% di GTSRB (tertinggi pada batch size 128); CNN klasik mencapai 99.86% | Kecepatan simulasi sirkuit kuantum sangat lambat; belum layak untuk inferensi real-time di GPU edge |
| 4 | `lee2022faust`<br>(Lee & Lee, 2022) | **C** | Mengatasi domain gap sim-to-real untuk rambu jalan tanpa akses ke data gambar sumber (*source-free UDA*) | SYNSIG ke GTSRB (43 kelas) | FAUST: Feature Alignment by Uncertainty & Self-Training pada ResNet backbone | Benchmark sim-to-real offline | Target domain classification accuracy (%) | Mencapai 95.8% (±0.2%) akurasi pada GTSRB hanya berbekal model sintetis SYNSIG tanpa gambar sumber | Memerlukan fase adaptasi self-training offline pada kumpulan target; belum adaptasi online streaming |
| 5 | `cao2023ocsort`<br>(Cao et al., 2023) | **F** | Mengatasi kegagalan Kalman filter klasik pada tracking video saat target bergerak non-linear atau mengalami oklusi | MOT17, MOT20, KITTI, DanceTrack | OC-SORT: Observation-Centric SORT (OCOS smoothing + momentum OCM + recovery OCR) | Video benchmark (pure CPU inference) | HOTA, MOTA, IDF1, FPS | Mencapai state-of-the-art MOTA (77.5) dan HOTA (63.2) dengan kecepatan inferensi 793 FPS pada single CPU | Mengasumsikan dinamika gerak momentum; tidak memodelkan ekspansi perspektif khusus rambu jalan |
| 6 | `devos2023effectiveness`<br>(De Vos et al., 2023) | **D** | Mengevaluasi efektivitas sistem Intelligent Speed Assistance (ISA) pada pengemudi truk komersial di simulator | Telemetri 34 pengemudi truk profesional (*i-DREAMS*) | Sistem ISA visual-auditory di kabin truk dengan intervensi speeding bertingkat | High-Fidelity Truck Simulator di Belgia | Mean speed, max speed, % speeding distance | Memangkas jarak pelanggaran kecepatan dari 13.4% ke 0.94% pada rute pedesaan batas truk 60 km/jam | Mengandalkan peta GPS digital pre-mapped; menegaskan batas legal truk (60) berbeda dari rambu jalan (70) |
| 7 | `farzipour2023local`<br>(Farzipour et al., 2023) | **A** | Mengembangkan model klasifikasi rambu jalan tahan blur dan variasi pencahayaan berbasis Vision Transformer | GTSRB (43 kelas) | Local Vision Transformer (Next-LVT) dengan mekanisme local self-attention patch | Offline GPU evaluation (Tesla T4) | Precision, Recall, F1-score, Top-1 Accuracy | Model Next-LVT mencapai akurasi 99.66% pada GTSRB; lebih tangguh terhadap degradasi visual dibanding CNN | Kebutuhan memori komputasi inferensi lebih berat dibanding arsitektur konvolusi ringan (ResNet18) |
| 8 | `hu2023survey`<br>(Hu et al., 2023) | **C** | Tinjauan komprehensif peran simulator dalam kemudi otonom, analisis Reality Gap, Sim2Real, dan Digital Twins | Komparasi CARLA, ETS2, GTA V, AirSim vs data riil | Taksonomi Sim2Real (domain randomization, parallel driving, digital twins) | Multi-simulator komparatif | Fidelity gap, domain discrepancy, control transferability | Merangkum peran simulator; merujuk ETS2 (Chen et al. 2019) sebagai platform parallel planning darurat | Dokumen berbentuk survei literatur; tidak menyajikan implementasi modul software baru |
| 9 | `alhindawi2024evaluation`<br>(Al-Hindawi et al., 2024) | **G** | Menguji kontroler PID Adaptive Cruise Control (ACC) di simulator kendaraan pada cuaca kering vs hujan lebat | Sensor Depth Camera & Radar di CARLA Town 10 | Longitudinal PID Controller + Safety distance headway policy | CARLA Simulator (Town 10, kondisi kering vs hujan lebat) | Waktu tempuh, headway distance, collision prevention | PID sukses mencegah tabrakan di kedua cuaca; waktu tempuh naik 69.57% saat hujan lebat demi jarak aman | Menggunakan sensor depth/radar ideal CARLA; tidak memperhitungkan latensi persepsi visual deep learning |
| 10 | `alsiyeu2024enhancing`<br>(Alsiyeu & Duisebekov, 2024) | **A** | Menangani ketidakseimbangan kelas pada dataset rambu GTSRB menggunakan augmentasi spesifik terarah | GTSRB (43 kelas) | Data Augmentation terarah (rotasi, shear, warna, deformasi) + YOLOv8 classifier | Offline evaluation | Overall Recognition Accuracy (%) | Akurasi pengenalan rambu YOLOv8 naik dari 83.7% (GTSRB baseline) menjadi 89.2% (+5.5%) | Evaluasi pada citra statis hasil crop; tidak menguji toleransi bounding box dinamis detektor |
| 11 | `chen2024msgcyolo`<br>(Chen & Fan, 2024) | **B** | Merancang detektor rambu ringan yang tangguh pada kondisi cuaca ekstrem (salju dan kabut tebal) | TT100K dengan augmentasi sintetis salju & kabut | MSGC-YOLOv8n: Multi-Scale Group Conv backbone + P2 Small Object Layer + Deformable Attention | Desktop GPU & Edge Nano | mAP@0.5, mAP@0.5:0.95, Parameters, FPS | mAP@0.5 naik 17.7% relatif (63.8% ke 75.1%) pada cuaca salju dengan parameter 4.51M dan kecepatan 142.2 FPS | Citra uji bersifat statis; tidak menguji temporal debouncing antar frame pada video streaming langsung |
| 12 | `chen2024yolots`<br>(Chen et al., 2024) | **B** | Deteksi rambu lalu lintas real-time berlatensi ultra-rendah dengan receptive field adaptif untuk target mikro | TT100K, GTSDB, CCTSDB2021 | YOLO-TS: Anchor-Free Feature Fusion + Receptive Field Optimization Module (RFOM) | GPU multi-tier (RTX 4090, Jetson AGX Orin) | mAP@0.5, FPS, Parameters | Mencapai mAP@0.5 91.8% pada TT100K dengan kecepatan 147.1 FPS di RTX 4090 dan 53.2 FPS di Jetson AGX Orin | Desain satu-tahap (deteksi+klasifikasi); jika ingin menambah rambu khusus baru, seluruh model harus dilatih ulang |
| 13 | `komisarenko2024improving`<br>(Komisarenko & Kull, 2024) | **A** | Mengkaji korelasi matematis dan empiris antara Focal Loss dan Temperature Scaling dalam kalibrasi neural network | CIFAR-100, CIFAR-10, TinyImageNet | Focal Loss ($\gamma$) dikombinasikan dengan Focal Temperature Scaling ($T$) | Offline GPU cluster | ECE, NLL (log-loss), Accuracy | Membuktikan Focal Loss membuat model underconfident; Focal Temperature Scaling memangkas ECE lebih baik dari TS biasa | Nilai temperatur optimal $T$ sensitif terhadap domain shift antara data validasi dan data operasional baru |
| 14 | `liang2024tuning`<br>(Liang et al., 2024) | **G** | Membuktikan bahwa tuning gain kontroler feedback (PID) longitudinal krusial pada performa ADAS hybrid di simulator | CARLA Leaderboard (16 skenario rute) | Integrasi Deep Neural Network trajectory planner (TCP) dengan tuned Longitudinal PID ($K_p, K_i, K_d$) | CARLA Simulator (versi 0.9.10) | Driving Score (DS), Route Completion, Infraction Score | Penyetelan gain PID longitudinal menaikkan Driving Score dari 73.21 ke 77.38 (rata-rata 16 skenario) | Tuning gain dilakukan secara empiris/grid-search untuk satu model mobil; belum adaptif terhadap variasi massa |
| 15 | `chaman2025deep`<br>(Chaman et al., 2025) | **D** | Integrasi deteksi rambu kecepatan dengan penggerak motor listrik EV ADAS | N/A | YOLOv11 + FOC motor PMSM | HIL simulation | mAP, settling time | **TIDAK BISA DIVERIFIKASI** (DOI 404 pada doi.org, naskah tidak dapat diakses di etasr.com) | Dieksklusikan dari rujukan primer proyek karena metadata dan teks tidak dapat diverifikasi secara legal |
| 16 | `gao2025robust`<br>(Gao & Machida, 2025) | **F** | Mencegah salah klasifikasi fatal pada rambu lalu lintas menggunakan N-Version ML dengan weighted voting | GTSRB (43 kelas) & ArTS | N-Version Machine Learning (NVML: AlexNet, VGG, EfficientNet) + Safety-aware weighted soft voting (FMEA) | Offline safety benchmark | Safety score, Robustness Accuracy, Misclassification count | Di bawah serangan adversarial PGD, weighted soft voting memangkas salah klasifikasi fatal SL2 sebesar 85.8% (338 ke 48) | Menjalankan ensemble multi-model melipatgandakan beban komputasi VRAM, tidak efisien untuk laptop entry-level |
| 17 | `ibrahim2025enhancing`<br>(Ibrahim & Zhou, 2025) | **B** | Mengoptimalkan YOLOv8 untuk deteksi rambu jalan pada perangkat edge bertenaga komputasi terbatas | GTSRB (43 kelas), TT100K | Enhanced YOLOv8 (Coordinate Attention + BiFPN + ODConv + LSKA) | Edge computing platform (Jetson Nano) | Precision, Recall, mAP, FPS | Mencapai mAP 91.5% di GTSRB (naik dari YOLOv5 baseline 87.3%), Precision 93%, Recall 90%, dan 45 FPS | Deteksi menurun drastis ketika rambu tertutup (*occlusion*) lebih dari 50% luas permukaan |
| 18 | `lee2025adaptive`<br>(Lee & Oh, 2025) | **G** | Mengembangkan kontroler PID adaptif untuk tracking kecepatan longitudinal kendaraan otonom dengan delay aktuator | Model dinamika longitudinal non-linear | Adaptive PID berbasis Recursive Least Squares (RLS) dengan konstrain saturasi | Simulasi closed-loop non-linear | Velocity tracking RMSE, parameter konvergensi | Meredam osilasi transien pengereman secara signifikan; RMSE galat kecepatan konvergen mendekati nol sepanjang iterasi | Memerlukan input telemetri kecepatan yang mulus; rentan osilasi jika sinyal sensor berderau tinggi |
| 19 | `marcomini2025using`<br>(Marcomini & Cunha, 2025) | **C** | Memvalidasi pemanfaatan citra game **Euro Truck Simulator 2 (ETS2)** untuk melatih model deteksi objek visual dunia nyata | Citra render Euro Truck Simulator 2 + citra jalan tol Brasil | Pipeline ekstraksi frame ETS2 + bounding box labeling + YOLOv3/v8/v11 | Euro Truck Simulator 2 & Workstation GTX 1080 | Precision, Recall, F1-Score, mAP (%) | Model pada data ETS2 mencapai mAP 98.49%–99.06% dan Precision/Recall 99.16% untuk deteksi gandar truk | Fokus pada deteksi gandar truk dari sudut roadside view; tidak menguji sudut pandang kabin maupun rambu |
| 20 | `sielemann2025synset`<br>(Sielemann et al., 2024) | **C** | Membangun kembaran sintetis GTSRB untuk mengukur secara kuantitatif degradasi performa akibat domain gap grafis sintetis | Synset Signset Germany (Cycles & OGRE) vs GTSRB | Procedural 3D rendering (105.500 citra sintetis) vs real GTSRB; dievaluasi pada ResNet | Engine grafis 3D (Blender/OGRE) | Top-1 Accuracy drop (percentage points) | Model dilatih pada GTSRB nyata (99.9%) mengalami drop akurasi 12.5 pp di Signset OGRE (87.4%) dan 22.8 pp di CATERED (77.1%) | Tidak menyertakan modul kontrol kendaraan; murni studi karakteristik representasi fitur visual |
| 21 | `vieira2025comparing`<br>(Vieira, 2025) | **A** | Menganalisis pengaruh teknik pra-pemrosesan citra kontras terhadap akurasi dan performa pengenalan rambu | GTSRB (43 kelas) | Evaluasi pra-pemrosesan HOG-SVM: baseline HOG, CLAHE-HOG, YUV-HOG, HUE-HOG | Offline benchmark | Accuracy, Precision, Recall, F1-Score | YUV-HOG memberikan akurasi tertinggi 91.25% (naik dari baseline 89.65%); CLAHE-HOG mencapai 90.33% (+0.68%) | Pra-pemrosesan diuji pada fitur HOG klasik; peningkatan akurasi moderat (<2 percentage points) |
| 22 | `wang2025yolollts`<br>(Lin et al., 2025) | **B** | Mengatasi kegagalan deteksi rambu jalan pada kondisi pencahayaan malam hari / gelap gulita di sistem ADAS | TT100K-Night, CNTSSS, GTSDB-Night | YOLO-LLTS: Multi-Branch Feature Interaction (MFIA) + Prior-Guided Enhancement (PGFE) | RTX 4090 & Edge platform | mAP@0.5, mAP@0.5:0.95, Parameters, FPS | Mencapai mAP@0.5 71.4% di TT100K-Night (+6.2% vs YOLOv8-L) pada 83.3 FPS; dan 74.8% di GTSDB-Night (+13.2%) pada 101 FPS | Struktur multi-branch menaikkan kompleksitas komputasi dan memori GPU dibanding model YOLO standar |
| 23 | `lazar2026multimodal`<br>(Lazar et al., 2026) | **F** | Memecahkan masalah tracking breakdown rambu jalan akibat distorsi skala perspektif non-linear pada video kendaraan | 221.068 sekuens video industri (60 negara) | Multi-modal Camera-LiDAR + Dual Motion-Model Tracker (kinematic order 2/3) | Video log playback & camera-LiDAR stream | Object Miss Ratio (OMR %), Recall, Precision | Mencapai OMR 0.49% pada 221.068 sekuens; membuktikan tracker non-linear meredam kegagalan track saat kendaraan mendekat | Memerlukan estimasi gerak kendaraan untuk mengompensasi transformasi perspektif non-linear |
| 24 | `urbinadominguez2026adastsr`<br>(Urbina-Dominguez et al., 2026) | **D** | Mengembangkan pipeline ADAS TSR video lengkap dengan filtrasi temporal dan notifikasi peringatan suara kabin | Dataset sirkuit perkotaan Andean (14 kelas, 14.11 km) | YOLO11/RT-DETR + Rule-based Temporal Filtering (3–5 frame persistence) + Voice Alert | Sirkuit perkotaan dunia nyata | Detection Rate (%), Redundant Alert Reduction (%) | Filtrasi temporal konsistensi 3–5 frame sukses memangkas peringatan suara redundan sebesar 73% dengan detection rate 94.7% | Sistem bersifat penasehat pasif (*warning alert*); belum dihubungkan ke loop kontrol aktif pedal gas/rem |
| 25 | `weng2026multiresolution`<br>(Weng & Yun, 2026) | **G** | Mengoptimalkan trade-off keselamatan antara akurasi model visual dan end-to-end latency pada sistem kemudi otonom | CARLA Autonomous Driving Challenge | Multi-Resolution CNN Backbone + Resolution-Aware Runtime Latency Budget Scheduler | CARLA Simulator (berbagai skenario urban) | Sensing-to-actuation latency (ms), Route completion, Collisions | Menunjukkan performa aman bertahan pada delay $\le 100\text{ ms}$, dan mengalami lonjakan tabrakan tajam (*failure cliff*) di $150\text{ ms}$ | Diuji pada kamera monokular di CARLA; belum mengevaluasi sinkronisasi IPC multi-proses pada game komersial |

---

## 2. Peta Tematik & Hubungan Antar Klaster

```mermaid
flowchart TD
    subgraph S["Lingkungan & Ekstraksi Data (Klaster E & C)"]
        E1["Simulator ETS2 / Game 3D\n(Marcomini 2025, Hu 2023)"] -->|Screen Capture Frame| C1["Domain Gap Render Sintetis\n(Sielemann 2024, Lee 2022)"]
    end

    subgraph P["Modul Persepsi Visual Real-Time (Klaster B & A)"]
        C1 --> B1["Deteksi Rambu Ringan\n(Chen/YOLO-TS 2024, Lin/YOLO-LLTS 2025)"]
        B1 -->|Crop ROI Rambu| A1["Klasifikasi GTSRB & Kalibrasi\n(Alsiyeu 2024, Komisarenko 2024, Küppers 2021)"]
    end

    subgraph T["Stabilisasi & Memori State (Klaster F & D)"]
        A1 --> F1["Temporal Filtering & Debouncing\n(Lazar 2026, Gao 2025, Urbina 2026)"]
        F1 -->|Batas Kecepatan Rambu| D1["State Manager & Arbitrase ISA\n(De Vos 2023, Regulasi Truk)"]
    end

    subgraph C["Kontrol Kendaraan & Aktuasi (Klaster G)"]
        D1 -->|Target Speed $v_{target}$| G1["Kontroler Longitudinal PID\n(Al-Hindawi 2024, Liang 2024, Lee 2025)"]
        E1 -->|SCS Telemetry $v_{aktual}$| G1
        G1 -->|Budget Latensi < 50ms (Weng 2026)| H1["Virtual Gamepad Actuator (Gas/Rem)"]
        H1 -->|Umpan Balik Kontrol| E1
    end
```

### Sintesis Keterkaitan Antar Klaster (Terkoreksi):
1. **Klaster E $\leftrightarrow$ Klaster C (Simulator & Reality Gap):**
   ETS2 menyediakan lingkungan jalan raya Eropa yang realistis (Marcomini 2025). Namun, Sielemann et al. (2024) membuktikan bahwa model yang hanya dilatih pada dataset foto dunia nyata (GTSRB) mengalami penurunan akurasi sebesar 12.5% hingga 22.8% saat dihadapkan pada render grafis 3D sintetis. Oleh karena itu, evaluasi domain gap dan teknik pra-pemrosesan citra kontras (Vieira 2025) diperlukan.
2. **Klaster B $\leftrightarrow$ Klaster A (Deteksi Objek Kecil $\to$ Klasifikasi & Kalibrasi):**
   Layar simulator memerlukan detektor ringan berlatensi rendah (Chen et al. 2024, Lin et al. 2025) untuk menemukan kotak rambu mikro. Hasil crop diteruskan ke ResNet18 GTSRB. Kalibrasi probabilitas *Temperature Scaling* (Komisarenko & Kull 2024, Küppers 2021) memastikan model tidak *overconfident* sebelum mengirim target batas kecepatan ke pengendali.
3. **Klaster F $\leftrightarrow$ Klaster D (Temporal Debouncing $\to$ Logika ISA & Arbitrase):**
   Mendeteksi rambu per frame pada video langsung menyebabkan *flickering*. Lazar et al. (2026) dan Urbina-Dominguez et al. (2026) membuktikan bahwa mekanisme konsistensi temporal (voting 3–5 frame) memangkas peringatan redundan hingga 73%. Logika ISA (De Vos et al. 2023) mempertahankan memori state kecepatan rambu hingga rambu berikutnya, dengan arbitrase batas statutori truk.
4. **Klaster G $\leftrightarrow$ Semua Klaster (Kontrol Longitudinal & Batas Latensi):**
   Temuan Weng & Yun (2026) serta Liang et al. (2024) menegaskan bahwa sistem otonom aman pada latensi delay $\le 100\text{ ms}$, namun mengalami keruntuhan performa (*failure cliff*) di sekitar $150\text{ ms}$. Seluruh pipeline (capture + deteksi + klasifikasi + PID) harus dirancang berada di bawah batas aman $\le 50\text{ ms}$ pada laptop RTX 3050.

---

## 3. Timeline Perkembangan Metode (2021–2026)

```
2021 ──► [Evolusi Kalibrasi Model Otomotif]
         • Küppers et al. merumuskan Detection ECE (D-ECE) untuk deteksi objek otomotif.

2022 ──► [Eksplorasi Edge ADAS & Sim-to-Real UDA]
         • Chen et al. membedah Openpilot L2: evaluasi monocular trajectory prediction (100 FPS di GTX 1080).
         • Lee & Lee merilis FAUST (Source-free sim-to-real transfer SYNSIG -> GTSRB akurasi 95.8%).
         • Kuros & Kryjak menguji Quantum Neural Networks untuk klasifikasi rambu GTSRB (94.4%).

2023 ──► [Transformers & Standardisasi Simulator]
         • Farzipour et al. menerapkan Local Vision Transformer (Next-LVT) pada GTSRB (akurasi 99.66%).
         • Hu et al. merilis survei besar Sim2Real & Digital Twins untuk simulator (ETS2/CARLA).
         • De Vos et al. membuktikan signifikansi keselamatan intervensi ISA pada pengemudi truk simulator.
         • Cao et al. merilis OC-SORT (tracking robust non-linear 793 FPS pada CPU).

2024 ──► [Deteksi Real-Time Ekstrem & Penyetelan Kontroler]
         • Chen et al. (YOLO-TS) mencapai deteksi rambu real-time 147 FPS di RTX 4090 / 53 FPS di Jetson AGX.
         • Chen & Fan (MSGC-YOLO) mengoptimalkan deteksi cuaca salju (mAP naik 17.7%, 142 FPS).
         • Komisarenko & Kull memformulasikan hubungan matematis Focal Loss & Temperature Scaling.
         • Liang et al. membuktikan tuning gain PID longitudinal menaikkan CARLA Driving Score dari 73.2 ke 77.4.
         • Al-Hindawi et al. menguji ketahanan PID ACC pada simulator cuaca buruk CARLA Town 10.
         • Sielemann et al. mempublikasikan Synset Signset Germany di IEEE ITSC (kuantifikasi drop 12.5–22.8 pp).

2025 ──► [Pemanfaatan Game Engine, Kontrol Adaptif & Low-Light]
         • Marcomini & Cunha membuktikan citra Euro Truck Simulator 2 (ETS2) valid secara statistik untuk melatih CNN.
         • Lin et al. (YOLO-LLTS) merancang detektor rambu malam hari low-light (74.8% mAP di GTSDB-Night).
         • Lee & Oh mempublikasikan adaptive PID berbasis RLS untuk meredam delay aktuator.
         • Gao & Machida merancang safety-aware weighted voting ensemble mereduksi salah klasifikasi fatal hingga 85.8%.
         • Vieira membandingkan pra-pemrosesan HOG-SVM (YUV-HOG mencapai 91.25%).

2026 ──► [Fusi Multi-Modal, Latensi End-to-End & Aplikasi Real-World]
         • Lazar et al. memecahkan distorsi perspektif non-linear rambu via Dual Motion Tracker (OMR 0.49%).
         • Weng & Yun memformulasikan batas latensi aman <= 100 ms dan failure cliff di 150 ms.
         • Urbina-Dominguez et al. mengimplementasikan sistem ADAS TSR video lengkap di kendaraan perkotaan.
```

---

## 4. Tabel Perbandingan Metode Teknis (Tervalidasi Teks Paper)

| Paper / Model | Tugas Utama | Dataset Uji | Akurasi / Performa Tervalidasi | Kecepatan / Latensi | Kebutuhan Hardware |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ResNet18 Baseline** (Proyek Kita) | Klasifikasi Rambu | GTSRB (43 kelas) | Acc: **98.47%**, ECE: **0.0047** | ~4 ms per crop | NVIDIA RTX 3050 Laptop (4 GB) |
| **Next-LVT** (Farzipour 2023) | Klasifikasi Rambu | GTSRB (43 kelas) | Acc: **99.66%**, Belgian: 99.8% | *tidak dilaporkan* | NVIDIA Tesla T4 |
| **QCNN Hybrid** (Kuros 2022) | Klasifikasi Rambu | GTSRB (43 kelas) | Acc: **92.54% – 94.40%** | Sangat lambat (>500 ms) | Simulator Qubit Klasik (CPU) |
| **FAUST ResNet** (Lee 2022) | Sim-to-Real UDA | SYNSIG $\to$ GTSRB | Target Acc: **95.80% (±0.2%)** | *tidak dilaporkan* | *tidak dilaporkan* |
| **CSDA YOLOv8** (Alsiyeu 2024) | Klasifikasi Imbalance | GTSRB (43 kelas) | Acc: **89.20%** (baseline 83.7%) | *tidak dilaporkan* | *tidak dilaporkan* |
| **Enhanced YOLOv8** (Ibrahim 2025) | Deteksi & Klasifikasi | GTSRB (43 kelas) | mAP: **91.50%**, Prec: 93%, Rec: 90% | **45 FPS** | NVIDIA Jetson Nano |
| **YOLO-TS** (Chen 2024) | Deteksi Real-Time | TT100K | mAP@0.5: **91.80%** | **147.1 FPS** (RTX 4090), **53.2 FPS** (AGX) | RTX 4090 / Jetson AGX Orin |
| **MSGC-YOLOv8n** (Chen 2024) | Deteksi Cuaca Buruk | TT100K-Snow | mAP@0.5: **75.10%** (+17.7% relatif) | **142.2 FPS** (Params 4.51M) | GPU Desktop |
| **YOLO-LLTS** (Lin 2025) | Deteksi Low-Light | GTSDB-Night | mAP@0.5: **74.80%** (+13.2% vs YOLOv8-L) | **101.0 FPS** (RTX 4090) | NVIDIA RTX 4090 |
| **YOLOv8/v11 ETS2** (Marcomini 2025) | Deteksi Berbasis Game | ETS2 Axles | mAP: **98.49%–99.06%**, P/R: **99.16%** | *tidak dilaporkan* | NVIDIA GTX 1080 |
| **OC-SORT** (Cao 2023) | Multi-Object Tracking | MOT17 / KITTI | HOTA: **63.2**, MOTA: **77.5** | **1.26 ms (793 FPS)** | Pure CPU (Single Core x86) |
| **Dual-Motion Tracker** (Lazar 2026) | Video Sign Tracking | 221k Video Log | OMR: **0.49%** | < 20 ms per frame | Automotive Grade SoC |
| **Openpilot L2** (Chen 2022) | Full End-to-End ADAS | comma2k19 | DE: **0.45m – 2.33m** (0-50m) | **100 FPS** (GTX 1080) | Qualcomm Snapdragon 845 / GPU |
| **Multi-Res CNN** (Weng 2026) | Kontrol Kemudi Otonom | CARLA Benchmark | Safe envelope: **delay $\le 100\text{ ms}$** | Failure cliff di $150\text{ ms}$ | Dedicated Automotive GPU |
| **Adaptive PID** (Lee 2025) | Kontrol Longitudinal | Non-linear Mobility | Velocity RMSE konvergen over iterasi | < 1 ms per update | Standar Embedded CPU |

---

## 5. Implikasi Langsung untuk Arsitektur ETS2 ADAS Kita

1. **Pipeline Modular Dua-Tahap Terbukti Paling Efisien:**
   Detektor bounding box ringan (YOLOv8n atau template ROI terarah) digabungkan dengan classifier ResNet18 GTSRB terkalibrasi. Ini memisahkan bobot deteksi dan klasifikasi sehingga mudah dioptimalkan pada RTX 3050 (4 GB VRAM).
2. **Kompensasi Domain Gap:**
   Hasil Sielemann et al. (drop 12.5–22.8 pp) menunjukkan perlunya pra-pemrosesan citra kontras (Vieira 2025) atau normalisasi histogram agar fitur visual render ETS2 mendekati distribusi foto riil GTSRB.
3. **Temporal Consistency Menghindari False Intervention:**
   Berdasarkan Lazar et al. (2026) dan Urbina-Dominguez et al. (2026), filtering temporal 3–5 frame berturut-turut merupakan keharusan untuk meredam kedipan deteksi dan mencegah perintah pengereman mendadak yang salah.
4. **Batas Anggaran Latensi (< 50 ms):**
   Sesuai temuan Weng & Yun (2026), siklus sensing-to-actuation harus dijaga jauh di bawah ambang batas bahaya 100–150 ms agar dinamika pengereman truk tetap stabil.
"""

with open('literature/mapping.md', 'w', encoding='utf-8') as f:
    f.write(mapping_content.strip() + '\n')

print("Updated mapping.md written successfully.")
