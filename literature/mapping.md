| 26 | guo2017calibration<br>(Guo et al., 2017) | **A** | peer-reviewed (dari luar filter tahun) | Fondasi kalibrasi keyakinan (Temperature Scaling) untuk neural network | *DOWNLOADED* |
| 27 | stallkamp2012man<br>(Stallkamp et al., 2012) | **A** | peer-reviewed (dari luar filter tahun) | Benchmark dataset GTSRB dan evaluasi awal komite CNN | *PAYWALLED* |
| 28 | he2016deep<br>(He et al., 2016) | **A** | peer-reviewed (dari luar filter tahun) | Arsitektur Deep Residual Learning (ResNet18) untuk klasifikasi citra | *DOWNLOADED* |\n# Pemetaan Literatur Ilmiah (Literature Mapping) - Edisi Revisi Integritas (Fase 4.8)
## Sistem ADAS Berbasis Simulator (ETS2 + GTSRB)

Dokumen ini memetakan 25 literatur ilmiah (2021–2026) yang telah diaudit secara mekanis melalui Crossref API dan arXiv API, serta diverifikasi langsung terhadap naskah PDF asli. Seluruh informasi hardware, dataset, metode, dan metrik telah disinkronkan dengan mencantumkan nomor halaman rujukan. Informasi yang tidak disebutkan dalam naskah asli ditandai secara eksplisit sebagai **"tidak dilaporkan"**.

---

## 1. Matriks Pemetaan Literatur Berdasarkan Klaster

| No | Paper ID & Penulis | Klaster | Tingkat Bukti | Kontribusi Utama | Dataset / Lingkungan Uji | Metode & Arsitektur | Hardware / Simulator | Metrik Utama | Temuan Kunci (Fakta Paper) | Keterbatasan / Gap Teridentifikasi |
| :-: | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `kuppers2021bayesian`<br>(Küppers et al., 2021) | **A** | `peer-reviewed` | Merumuskan kalibrasi ketidakpastian epistemik berbasis Bayesian pada model deteksi objek otomotif | Cityscapes, MS COCO (Hal. 4) | Bayesian Confidence Calibration & scaling | GPU cluster (spesifik *tidak dilaporkan*) | Detection ECE (D-ECE), ECE (Hal. 2, 5) | Menurunkan D-ECE secara signifikan pada deteksi objek otomotif di skenario perkotaan | Diuji pada detektor 2D umum; belum mengevaluasi domain shift pada simulator game |
| 2 | `chen2022openpilot`<br>(Chen et al., 2022) | **E** | `preprint` | Membedah dan mengevaluasi sistem ADAS Level 2 open-source (openpilot) pada perangkat tunggal | comma2k19, nuScenes (Hal. 6) | Supercombo: EfficientNet + GRU temporal trajectory prediction (Hal. 3) | Qualcomm Snapdragon 845 & NVIDIA GTX 1080 (Hal. 12) | Displacement Error (DE in meters), Jerk, FPS (Hal. 11, 12) | Supercombo mencapai error trajectory 0.45m–2.33m (0–50m) dengan kecepatan 100 FPS di GTX 1080 | Arsitektur monolitik; rentan distribution drift pada cuaca buruk; fitur persepsi menyatu |
| 3 | `kuros2022deep`<br>(Kuros & Kryjak, 2022) | **A** | `peer-reviewed` | Menguji arsitektur hybrid deep learning klasik dan Quantum Neural Networks (QCNN) untuk klasifikasi rambu jalan | GTSRB (43 kelas) (Hal. 2) | Hybrid Classical-Quantum CNN (Parameterized Quantum Circuit via PennyLane) (Hal. 3) | Simulator Qubit Klasik CPU (spesifikasi *tidak dilaporkan*) | Accuracy, Precision, Recall, F-beta (Hal. 6, 8) | QNN mencapai akurasi 92.54%–94.40% di GTSRB (Hal. 8); CNN klasik mencapai 99.86% (Hal. 8) | Latensi komputasi *tidak dilaporkan*; simulasi sirkuit kuantum CPU sangat lambat untuk edge real-time |
| 4 | `lee2022faust`<br>(Lee & Lee, 2023) | **C** | `peer-reviewed` | Mengatasi domain gap sim-to-real untuk rambu jalan tanpa akses data sumber (*source-free UDA*) | SYNSIG ke GTSRB (43 kelas) (Hal. 5) | FAUST: Feature Alignment by Uncertainty & Self-Training pada ResNet (Hal. 3) | Hardware komputasi *tidak dilaporkan* | Target domain classification accuracy (%) (Hal. 6) | Mencapai akurasi $95.80\% \pm 0.2\%$ pada adaptasi SYNSIG $\to$ GTSRB tanpa data sumber (Hal. 6, Tabel 1) | Memerlukan fase adaptasi self-training offline; belum mendukung adaptasi online streaming |
| 5 | `cao2023ocsort`<br>(Cao et al., 2023) | **F** | `peer-reviewed` | Mengatasi kegagalan Kalman filter klasik pada tracking video saat target bergerak non-linear atau oklusi | MOT17, MOT20, KITTI, DanceTrack (Hal. 5) | OC-SORT: Observation-Centric SORT (OCOS + OCM + OCR) (Hal. 3) | Single CPU x86 (Hal. 1, 7) | HOTA, MOTA, IDF1, FPS (Hal. 6, 7) | Mencapai MOTA 77.5 dan HOTA 63.2 dengan kecepatan 793 FPS pada CPU tunggal (Hal. 7, Tabel 4) | Mengasumsikan gerak momentum linier; tidak memodelkan ekspansi perspektif non-linear rambu |
| 6 | `farzipour2023local`<br>(Farzipour et al., 2023) | **A** | `peer-reviewed` | Model klasifikasi rambu jalan tahan blur dan variasi pencahayaan berbasis Vision Transformer | GTSRB & PTSD (Persian Traffic Sign Dataset) (Hal. 1, 5) | Local Vision Transformer (Next-LVT) + Locality Module + AugMix (Hal. 2, 3) | NVIDIA Tesla T4 (Google Colab) (Hal. 5) | Top-1 Accuracy, Parameters, GFLOPS (Hal. 5) | Mencapai akurasi 99.66% pada GTSRB dan 99.80% pada PTSD (Hal. 1, 5, Tabel I & II) | Latensi inferensi milidetik *tidak dilaporkan*; komputasi Transformer lebih berat dari CNN ringan |
| 7 | `hu2023survey`<br>(Hu et al., 2024) | **E** | `peer-reviewed` | Tinjauan komprehensif peran simulator dalam kemudi otonom, Reality Gap, Sim2Real, dan Digital Twins | Komparasi CARLA, ETS2, GTA V, AirSim (Hal. 11, 12) | Taksonomi Sim2Real (domain randomization, parallel driving, digital twins) (Hal. 4) | Multi-simulator komparatif (Hal. 12) | Fidelity gap, sensor discrepancy (*kualitatif*) (Hal. 12) | Merangkum peran simulator; merujuk ETS2 (Chen et al. 2019) sebagai platform parallel planning (Hal. 12) | Paper survei literatur; tidak menyajikan modul software baru atau eksperimen numerik mandiri |
| 8 | `devos2023effectiveness`<br>(De Vos et al., 2023) | **D** | `peer-reviewed` | Mengevaluasi efektivitas sistem Intelligent Speed Assistance (ISA) pada pengemudi truk komersial di simulator | Telemetri 34 pengemudi truk profesional (*i-DREAMS*) (Hal. 4) | Sistem ISA visual-auditory di kabin truk dengan intervensi speeding bertingkat (Hal. 3) | High-Fidelity Truck Driving Simulator di Belgia (WIVAS) (Hal. 3) | Mean speed, Max speed, % speeding distance (Hal. 6, 8) | Jarak pelanggaran kecepatan turun dari 13.4% ke 0.94% ($p < 0.001$) pada rute batas truk 60 km/jam (Hal. 8, Tabel 5) | Mengandalkan peta digital GPS pre-mapped; batas legal truk (60 km/jam) berbeda dari rambu jalan (70 km/jam) (Hal. 11) |
| 9 | `alhindawi2024evaluation`<br>(Al-Hindawi et al., 2024) | **G** | `preprint` | Menguji kontroler PID Adaptive Cruise Control (ACC) di simulator kendaraan pada cuaca kering vs hujan lebat | CARLA Town 10 (Hal. 1, 4) | Longitudinal PID Controller + Safety distance headway policy (Hal. 3) | CARLA Simulator Town 10 (hardware host *tidak dilaporkan*) | Waktu tempuh, headway distance, collision prevention (Hal. 4, 5) | PID sukses mencegah tabrakan di kedua cuaca; waktu tempuh bertambah 69.57% saat hujan lebat demi jarak aman (Hal. 5) | Mengasumsikan sensor radar/depth ideal CARLA; tidak memperhitungkan latensi persepsi visi komputer |
| 10 | `alsiyeu2024enhancing`<br>(Alsiyeu & Duisebekov, 2024) | **A** | `preprint` | Menangani ketidakseimbangan kelas pada dataset rambu GTSRB menggunakan augmentasi terarah | GTSRB (43 kelas) (Hal. 3) | Tailored Data Augmentation (rotasi, shear, HSV, blur) + YOLOv8-cls (Hal. 4) | Hardware komputasi *tidak dilaporkan* | Recognition Accuracy (%), Precision, Recall (Hal. 8, 9) | Akurasi pengenalan rambu naik dari 83.7% (baseline) menjadi 89.2% (+5.5%) (Hal. 9, Tabel 3) | Diuji pada citra crop statis; tidak menguji toleransi bounding box dinamis detektor real-time |
| 11 | `chen2024msgcyolo`<br>(Chen & Fan, 2024) | **B** | `peer-reviewed` | Merancang detektor rambu ringan yang tangguh pada kondisi cuaca ekstrem (salju dan kabut) | TT100K-Snow sintetis (Hal. 6, 11) | MSGC-YOLOv8n: Multi-Scale Group Conv + P2 layer + Deformable Attention (Hal. 3) | Desktop GPU (spesifikasi *tidak dilaporkan*) | mAP@0.5, mAP@0.5:0.95, Parameters, FPS (Hal. 11, 12) | mAP@0.5 naik dari 63.8% ke 75.1% (+17.7% relatif); mAP@0.5:0.95 naik dari 48.0% ke 56.7%; Params 4.51M; 142.2 FPS (Hal. 11, 12) | Citra uji bersumber dari dataset statis; tidak menguji temporal debouncing antar-frame video |
| 12 | `chen2024yolots`<br>(Chen et al., 2025) | **B** | `peer-reviewed` | Deteksi rambu lalu lintas real-time berlatensi rendah dengan receptive field adaptif untuk target mikro | TT100K, GTSDB, CCTSDB2021 (Hal. 6) | YOLO-TS: Anchor-Free Fusion + Receptive Field Optimization Module (RFOM) (Hal. 3) | NVIDIA RTX 4090 & Jetson AGX Orin (Hal. 8, 10) | mAP@0.5, FPS, Parameters (Hal. 8, 10) | Mencapai mAP@0.5 91.8% pada TT100K dengan 147.1 FPS di RTX 4090 dan 53.2 FPS di Jetson AGX Orin (Hal. 8, 10, Tabel V & VII) | Arsitektur satu-tahap (deteksi+klasifikasi gabung); penambahan rambu baru memerlukan retrain penuh |
| 13 | `komisarenko2024improving`<br>(Komisarenko & Kull, 2024) | **A** | `peer-reviewed` | Mengkaji korelasi matematis dan empiris antara Focal Loss dan Temperature Scaling dalam kalibrasi NN | CIFAR-10, CIFAR-100, TinyImageNet (Hal. 5) | Focal Loss ($\gamma$) dikombinasikan dengan Focal Temperature Scaling ($T$) (Hal. 3) | Hardware komputasi *tidak dilaporkan* | ECE, NLL (log-loss), Top-1 Accuracy (Hal. 6, 7) | Membuktikan Focal Loss mendorong model underconfident; Focal Temperature Scaling memangkas ECE lebih baik dari TS biasa (Hal. 7, Tabel 1) | Nilai temperatur optimal $T$ sensitif terhadap domain shift antara data validasi dan data operasional |
| 14 | `liang2024tuning`<br>(Liang et al., 2024) | **G** | `peer-reviewed` | Membuktikan bahwa tuning gain kontroler feedback (PID) longitudinal krusial pada performa ADAS di simulator | CARLA Leaderboard (16 skenario rute) (Hal. 4) | Integrasi DNN trajectory planner (TCP) dengan tuned Longitudinal PID ($K_p, K_i, K_d$) (Hal. 2) | CARLA Simulator v0.9.10 (host hardware *tidak dilaporkan*) | Driving Score (DS), Route Completion, Infraction Score (Hal. 5, 6) | Penyetelan gain PID menaikkan Driving Score dari 73.21 ke 77.38 (rata-rata 16 skenario) (Hal. 6, Tabel 1) | Tuning gain dilakukan secara empiris/grid-search untuk satu mobil; belum adaptif terhadap variasi massa |
| 15 | `chaman2025deep`<br>(Chaman et al., 2025) | **D** | `tidak terverifikasi` | Integrasi deteksi rambu kecepatan dengan penggerak motor listrik EV ADAS | *tidak dilaporkan* | YOLOv11 + FOC motor PMSM (*klaim abstrak*) | HIL simulation (*klaim abstrak*) | mAP, settling time (*klaim abstrak*) | **TIDAK BISA DIVERIFIKASI** (DOI 404 pada doi.org, naskah tidak dapat diakses di portal ETASR) | Dieksklusikan dari rujukan primer proyek karena metadata dan teks tidak dapat diverifikasi secara legal |
| 16 | `gao2025robust`<br>(Gao et al., 2025) | **F** | `preprint` | Mencegah salah klasifikasi fatal pada rambu lalu lintas menggunakan N-Version ML dengan weighted voting | GTSRB (43 kelas) & ArTS (Hal. 9) | N-Version Machine Learning (NVML: AlexNet, VGG, EfficientNet) + Safety-aware weighted soft voting (Hal. 4, 7) | Hardware komputasi *tidak dilaporkan* | Safety score, Robustness Accuracy, Misclassification count (Hal. 10, 16) | Di bawah serangan adversarial PGD, weighted soft voting memangkas misklasifikasi kritis SL2 dari 338 ke 48 (reduksi 85.8%) (Hal. 20, Tabel 22) | Menjalankan ensemble multi-model melipatgandakan beban komputasi VRAM; kurang efisien untuk edge |
| 17 | `ibrahim2025enhancing`<br>(Ibrahim & Zhou, 2025) | **B** | `tesis-laporan` | Mengoptimalkan YOLOv8 untuk deteksi rambu jalan pada perangkat edge bertenaga terbatas | GTSRB (43 kelas), TT100K (Hal. 15) | Enhanced YOLOv8 (Coordinate Attention + BiFPN + ODConv + LSKA) (Hal. 12) | NVIDIA Jetson Nano (Hal. 21) | Precision, Recall, mAP, FPS (Hal. 20, 21) | Mencapai mAP 91.5% di GTSRB (naik dari YOLOv5 baseline 87.3%), Precision 93%, Recall 90%, dan 45 FPS di Jetson Nano (Hal. 20, 21) | Performa deteksi menurun drastis ketika rambu tertutup (*occlusion*) lebih dari 50% luas permukaan |
| 18 | `lee2025adaptive`<br>(Lee & Oh, 2025) | **G** | `peer-reviewed` | Kontroler PID adaptif untuk tracking kecepatan longitudinal kendaraan otonom dengan delay aktuator | Model dinamika longitudinal non-linear (Hal. 3) | Adaptive PID berbasis Recursive Least Squares (RLS) dengan konstrain saturasi (Hal. 4, 6) | Lingkungan simulasi numerik MATLAB/Simulink (hardware *tidak dilaporkan*) | Velocity tracking error RMSE, parameter konvergensi (Hal. 18, 20) | Meredam osilasi pengereman; RMSE galat kecepatan konvergen mendekati nol sepanjang iterasi adaptasi (Hal. 20, Gbr. 17) | Waktu eksekusi komputasi per update *tidak dilaporkan*; memerlukan input telemetri kecepatan yang mulus |
| 19 | `marcomini2025using`<br>(Marcomini & Cunha, 2025) | **E** | `preprint` | Memvalidasi pemanfaatan citra game **Euro Truck Simulator 2 (ETS2)** untuk melatih model deteksi objek | Citra render Euro Truck Simulator 2 + citra jalan tol Brasil (Hal. 5, 6) | Pipeline ekstraksi frame ETS2 + bounding box labeling + YOLOv3/v8/v11 (Hal. 6, 7) | Euro Truck Simulator 2 & NVIDIA GeForce GTX 1080 (Hal. 7) | Precision, Recall, F1-Score, mAP (%) (Hal. 11, 12) | Model pada data ETS2 mencapai mAP 98.49%–99.06% dan Precision/Recall 99.16% untuk deteksi gandar truk (Hal. 12, Tabel 4) | Fokus pada deteksi gandar truk dari kamera pinggir jalan (*roadside view*); tidak menguji sudut pandang kabin maupun rambu |
| 20 | `sielemann2025synset`<br>(Sielemann et al., 2024) | **C** | `peer-reviewed` | Membangun kembaran sintetis GTSRB untuk mengukur degradasi performa akibat domain gap grafis sintetis | Synset Signset Germany (Cycles & OGRE) vs GTSRB (Hal. 3, 4) | Procedural 3D rendering (105.500 citra sintetis) vs real GTSRB dievaluasi pada ResNet (Hal. 3, 5) | Engine grafis 3D (Blender Cycles & OGRE 3D) (Hal. 3) | Top-1 Accuracy drop (percentage points) (Hal. 6) | Model dilatih pada GTSRB nyata (99.9%) mengalami drop akurasi 12.5 pp di Signset OGRE (87.4%) dan 22.8 pp di CATERED (77.1%) (Hal. 6, Tabel II) | Tidak menyertakan modul kontrol kendaraan; murni studi karakteristik representasi fitur visual |
| 21 | `vieira2025comparing`<br>(Vieira, 2025) | **C** | `tesis-laporan` | Menganalisis pengaruh teknik pra-pemrosesan citra terhadap akurasi pengenalan rambu HOG-SVM | GTSRB (43 kelas) (Hal. 5) | Evaluasi pra-pemrosesan: baseline HOG, CLAHE-HOG, YUV-HOG, HUE-HOG (Hal. 5, 6) | Hardware komputasi *tidak dilaporkan* | Accuracy, Precision, Recall, F1-Score (Hal. 8) | YUV-HOG memberikan akurasi tertinggi 91.25% (naik dari baseline 89.65%); CLAHE-HOG mencapai 90.33% (+0.68%) (Hal. 8, Tabel 2) | Pra-pemrosesan diuji pada model fitur klasik (HOG-SVM); peningkatan akurasi tergolong moderat (<2 pp) |
| 22 | `lin2025yolollts`<br>(Lin et al., 2025) | **B** | `peer-reviewed` | Mengatasi kegagalan deteksi rambu jalan pada kondisi pencahayaan malam hari / low-light di sistem ADAS | TT100K-Night, CNTSSS, GTSDB-Night (Hal. 8) | YOLO-LLTS: Multi-Branch Feature Interaction (MFIA) + Prior-Guided Enhancement (PGFE) (Hal. 3, 5) | NVIDIA GeForce RTX 4090 (Hal. 12) | mAP@0.5, mAP@0.5:0.95, Parameters, FPS (Hal. 11, 12) | Mencapai mAP@0.5 71.4% di TT100K-Night (+6.2% vs YOLOv8-L) pada 83.3 FPS; dan 74.8% di GTSDB-Night (+13.2%) pada 101.0 FPS (Hal. 11, 12) | Kebutuhan komputasi multi-branch lebih tinggi dari arsitektur standar; belum diuji adaptasi kontrol |
| 23 | `lazar2026multimodal`<br>(Lazar et al., 2026) | **F** | `preprint` | Memecahkan masalah tracking breakdown rambu jalan akibat distorsi skala perspektif non-linear pada video | 221.068 sekuens video industri (60 negara) (Hal. 1, 7) | Multi-modal Camera-LiDAR + Dual Motion-Model Tracker (kinematic order 2/3) (Hal. 4, 6) | Hardware komputasi *tidak dilaporkan* | Object Miss Ratio (OMR %), Precision, Recall (Hal. 11) | Mencapai OMR 0.49% pada 221.068 sekuens; membuktikan tracker non-linear meredam kegagalan track saat mobil mendekat (Hal. 1, 11, Tabel III) | Latensi inferensi milidetik dan target hardware embedded *tidak dilaporkan* di paper |
| 24 | `urbinadominguez2026adastsr`<br>(Urbina-Dominguez et al., 2026) | **D** | `peer-reviewed` | Mengembangkan pipeline ADAS TSR video lengkap dengan filtrasi temporal dan notifikasi peringatan suara kabin | Dataset sirkuit perkotaan Cuenca, Ekuador (14 kelas, 14.11 km) (Hal. 6, 8) | YOLO11/RT-DETR + Rule-based Temporal Filtering (3–5 frame persistence) + Voice Alert (Hal. 4, 11) | On-board vehicle computer di kendaraan nyata (Hal. 9) | Detection Rate (%), Redundant Alert Reduction (%) (Hal. 1, 22) | Filtrasi temporal konsistensi 3–5 frame sukses memangkas peringatan suara redundan sebesar 73% dengan detection rate 94.7% (Hal. 1, 22) | Sistem bersifat penasehat audio pasif; belum dihubungkan ke kendali loop tertutup pedal gas/rem fisik |
| 25 | `weng2026multiresolution`<br>(Weng & Yun, 2026) | **G** | `preprint` | Mengoptimalkan trade-off keselamatan antara akurasi model visual dan end-to-end latency pada sistem kemudi otonom | CARLA NoCrash benchmark & Town01/Town02 (Hal. 3, 4) | Multi-Resolution CNN Backbone + Resolution-Aware Runtime Latency Budget Scheduler (Hal. 2, 3) | CARLA Simulator (hardware spesifik host *tidak dilaporkan*) | Route Completion (%), Collisions, Injected Delay (ms) (Hal. 3, 4, 5) | Pada periode kontrol nominal 50 ms (20 Hz), operasi aman bertahan pada delay $\le 100\text{ ms}$; mengalami lonjakan tabrakan tajam (*failure cliff*) di $150\text{ ms}$ (Hal. 4) | Diuji pada kamera monokular di CARLA; belum mengevaluasi sinkronisasi IPC multi-proses pada game komersial |

---

## 2. Peta Tematik & Hubungan Antar Klaster

```mermaid
flowchart TD
    subgraph E["Simulator & Reality Gap (Klaster E & C)"]
        E1["Euro Truck Simulator 2 (ETS2)
(Marcomini 2025, Hu 2023)"]
        C1["Analisis Sim-to-Real Domain Gap
(Sielemann 2024, Vieira 2025, Lee 2023)"]
        E1 -.->|Frame Buffer Kabin Truk| C1
    end

    subgraph P["Modul Persepsi Visual Real-Time (Klaster B & A)"]
        C1 --> B1["Deteksi Rambu Ringan
(Chen/YOLO-TS 2025, Lin/YOLO-LLTS 2025)"]
        B1 -->|Crop ROI Rambu| A1["Klasifikasi GTSRB & Kalibrasi
(Alsiyeu 2024, Komisarenko 2024, Küppers 2021)"]
    end

    subgraph T["Stabilisasi & Memori State (Klaster F & D)"]
        A1 --> F1["Temporal Filtering & Debouncing
(Lazar 2026, Gao 2025, Urbina 2026)"]
        F1 -->|Batas Kecepatan Rambu| D1["State Manager & Arbitrase ISA
(De Vos 2023, Konfigurasi Truk)"]
    end

    subgraph C["Kontrol Kendaraan & Aktuasi (Klaster G)"]
        D1 -->|Target Speed $v_{target}$| G1["Kontroler Longitudinal PID
(Al-Hindawi 2024, Liang 2024, Lee 2025)"]
        E1 -->|SCS Telemetry $v_{aktual}$| G1
        G1 -->|Delay Loop Aman <= 100ms (Weng 2026)| H1["Virtual Gamepad Actuator (Gas/Rem)"]
        H1 -->|Umpan Balik Kontrol| E1
    end
```

### Sintesis Keterkaitan Antar Klaster:
1. **Klaster E $\leftrightarrow$ Klaster C (Simulator & Reality Gap):**
   ETS2 menyediakan lingkungan jalan raya Eropa yang fotorealistis (Marcomini 2025). Namun, Sielemann et al. (2024) membuktikan bahwa model yang hanya dilatih pada dataset foto dunia nyata (GTSRB) mengalami penurunan akurasi sebesar 12.5 hingga 22.8 persentase poin saat dihadapkan pada render grafis 3D sintetis. Oleh karena itu, evaluasi domain gap dan teknik pra-pemrosesan citra kontras (Vieira 2025) diperlukan.
2. **Klaster B $\leftrightarrow$ Klaster A (Deteksi Objek Kecil $\to$ Klasifikasi & Kalibrasi):**
   Layar simulator memerlukan detektor ringan berlatensi rendah (Chen et al. 2025, Lin et al. 2025) untuk menemukan kotak rambu mikro. Hasil crop diteruskan ke ResNet18 GTSRB. Kalibrasi probabilitas *Temperature Scaling* (Komisarenko & Kull 2024, Küppers 2021) memastikan model tidak *overconfident* sebelum mengirim target batas kecepatan ke pengendali.
3. **Klaster F $\leftrightarrow$ Klaster D (Temporal Debouncing $\to$ Logika ISA & Arbitrase):**
   Mendeteksi rambu per frame pada video langsung menyebabkan *flickering*. Lazar et al. (2026) dan Urbina-Dominguez et al. (2026) membuktikan bahwa mekanisme konsistensi temporal (voting 3–5 frame) memangkas peringatan suara redundan hingga 73%. Logika ISA (De Vos et al. 2023) mempertahankan memori state kecepatan rambu hingga rambu berikutnya, dengan arbitrase parameter batas kecepatan truk.
4. **Klaster G $\leftrightarrow$ Semua Klaster (Kontrol Longitudinal & Batas Latensi):**
   Temuan Weng & Yun (2026) menegaskan bahwa performa keselamatan stabil bertahan pada injected delay $\le 100\text{ ms}$ (pada kontrol period nominal 50 ms), namun mengalami keruntuhan keselamatan (*failure cliff*) di mana tabrakan melonjak drastis pada delay $150\text{ ms}$. Seluruh pipeline (capture + deteksi + klasifikasi + PID) harus dijaga berada di bawah batas aman tersebut pada laptop RTX 3050.

---

## 3. Timeline Perkembangan Metode (2021–2026)

```
2021 ──► [Evolusi Kalibrasi Model Otomotif]
         • Küppers et al. merumuskan Detection ECE (D-ECE) untuk deteksi objek otomotif.

2022 ──► [Eksplorasi Edge ADAS & Sim-to-Real UDA]
         • Chen et al. membedah Openpilot L2: evaluasi monocular trajectory prediction (100 FPS di GTX 1080).
         • Kuros & Kryjak menguji Quantum Neural Networks untuk klasifikasi rambu GTSRB (94.4%).

2023 ──► [Transformers, Sim-to-Real & Standardisasi Simulator]
         • Lee & Lee merilis FAUST (Source-free sim-to-real transfer SYNSIG -> GTSRB akurasi 95.8%).
         • Farzipour et al. menerapkan Local Vision Transformer (Next-LVT) pada GTSRB (99.66%) & PTSD (99.8%).
         • De Vos et al. membuktikan signifikansi keselamatan intervensi ISA pada pengemudi truk simulator.
         • Cao et al. merilis OC-SORT (tracking robust non-linear 793 FPS pada CPU).

2024 ──► [Deteksi Cuaca Buruk, Teori Kalibrasi & Penyetelan Kontroler]
         • Hu et al. merilis survei Sim2Real & Digital Twins untuk simulator (ETS2/CARLA).
         • Chen & Fan (MSGC-YOLO) mengoptimalkan deteksi cuaca salju (mAP@0.5 75.1%, 142 FPS).
         • Komisarenko & Kull memformulasikan hubungan matematis Focal Loss & Temperature Scaling.
         • Liang et al. membuktikan tuning gain PID longitudinal menaikkan CARLA Driving Score dari 73.2 ke 77.4.
         • Al-Hindawi et al. menguji ketahanan PID ACC pada simulator cuaca buruk CARLA Town 10.
         • Sielemann et al. mempublikasikan Synset Signset Germany di IEEE ITSC (kuantifikasi drop 12.5–22.8 pp).

2025 ──► [Pemanfaatan Game Engine, Kontrol Adaptif & Deteksi Real-Time Ekstrem]
         • Chen et al. (YOLO-TS) mencapai deteksi rambu real-time 147 FPS di RTX 4090 / 53 FPS di Jetson AGX.
         • Lin et al. (YOLO-LLTS) merancang detektor rambu low-light malam hari (74.8% mAP di GTSDB-Night).
         • Marcomini & Cunha membuktikan citra Euro Truck Simulator 2 (ETS2) valid secara statistik untuk CNN.
         • Lee & Oh mempublikasikan adaptive PID berbasis RLS untuk meredam osilasi delay aktuator.
         • Gao et al. merancang safety-aware weighted voting ensemble mereduksi salah klasifikasi fatal hingga 85.8%.
         • Vieira membandingkan pra-pemrosesan HOG-SVM (YUV-HOG mencapai 91.25%).

2026 ──► [Fusi Multi-Modal, Latensi End-to-End & Aplikasi Real-World]
         • Lazar et al. memecahkan distorsi perspektif non-linear rambu via Dual Motion Tracker (OMR 0.49%).
         • Weng & Yun memformulasikan batas latensi aman delay <= 100 ms dan failure cliff di 150 ms.
         • Urbina-Dominguez et al. mengimplementasikan sistem ADAS TSR video lengkap di kendaraan perkotaan.
```

---

## 4. Tabel Perbandingan Metode Teknis (Murni Tervalidasi Literatur)

Tabel berikut hanya memuat data hasil evaluasi yang dilaporkan langsung dalam naskah paper yang disurvei:

| Paper / Model | Tugas Utama | Dataset Uji | Akurasi / Performa Tervalidasi | Kecepatan / Latensi | Kebutuhan Hardware |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Next-LVT** (Farzipour 2023) | Klasifikasi Rambu | GTSRB & PTSD (Hal. 1, 5) | GTSRB: **99.66%**, PTSD: **99.80%** (Hal. 5) | *tidak dilaporkan* | NVIDIA Tesla T4 (Hal. 5) |
| **QCNN Hybrid** (Kuros 2022) | Klasifikasi Rambu | GTSRB (43 kelas) (Hal. 2) | Acc: **92.54% – 94.40%** (Hal. 8) | *tidak dilaporkan* | Simulator Qubit CPU (spesifikasi tidak dilaporkan) |
| **FAUST ResNet** (Lee 2023) | Sim-to-Real UDA | SYNSIG $\to$ GTSRB (Hal. 5) | Target Acc: **95.80% ($\pm 0.2\%$)** (Hal. 6) | *tidak dilaporkan* | *tidak dilaporkan* |
| **CSDA YOLOv8** (Alsiyeu 2024) | Klasifikasi Imbalance | GTSRB (43 kelas) (Hal. 3) | Acc: **89.20%** (baseline 83.7%) (Hal. 9) | *tidak dilaporkan* | *tidak dilaporkan* |
| **Enhanced YOLOv8** (Ibrahim 2025) | Deteksi & Klasifikasi | GTSRB (43 kelas) (Hal. 15) | mAP: **91.50%**, Prec: 93%, Rec: 90% (Hal. 20) | **45 FPS** (Hal. 21) | NVIDIA Jetson Nano (Hal. 21) |
| **YOLO-TS** (Chen 2025) | Deteksi Real-Time | TT100K (Hal. 6) | mAP@0.5: **91.80%** (Hal. 8) | **147.1 FPS** (RTX 4090), **53.2 FPS** (AGX) (Hal. 8, 10) | RTX 4090 / Jetson AGX Orin (Hal. 8, 10) |
| **MSGC-YOLOv8n** (Chen 2024) | Deteksi Cuaca Buruk | TT100K-Snow (Hal. 6, 11) | mAP@0.5: **75.10%**, mAP@0.5:0.95: **56.70%** (Hal. 11, 12) | **142.2 FPS** (Params 4.51M) (Hal. 11, 12) | Desktop GPU (spesifikasi tidak dilaporkan) |
| **YOLO-LLTS** (Lin 2025) | Deteksi Low-Light | GTSDB-Night (Hal. 8) | mAP@0.5: **74.80%** (+13.2% vs YOLOv8-L) (Hal. 12) | **101.0 FPS** (RTX 4090) (Hal. 12) | NVIDIA RTX 4090 (Hal. 12) |
| **YOLOv8/v11 ETS2** (Marcomini 2025) | Deteksi Berbasis Game | ETS2 Axles (Hal. 5, 6) | mAP: **98.49%–99.06%**, P/R: **99.16%** (Hal. 12) | *tidak dilaporkan* | NVIDIA GTX 1080 (Hal. 7) |
| **OC-SORT** (Cao 2023) | Multi-Object Tracking | MOT17 / KITTI (Hal. 5) | HOTA: **63.2**, MOTA: **77.5** (Hal. 6) | **1.26 ms (793 FPS)** (Hal. 7) | Pure CPU (Single Core x86) (Hal. 1, 7) |
| **Dual-Motion Tracker** (Lazar 2026) | Video Sign Tracking | 221k Video Log (Hal. 1, 7) | OMR: **0.49%** (Hal. 1, 11) | *tidak dilaporkan* | *tidak dilaporkan* |
| **Openpilot L2** (Chen 2022) | Full End-to-End ADAS | comma2k19 (Hal. 6) | DE: **0.45m – 2.33m** (0-50m) (Hal. 11) | **100 FPS** (GTX 1080) (Hal. 12) | Snapdragon 845 / GTX 1080 (Hal. 12) |
| **Multi-Res CNN** (Weng 2026) | Kontrol Kemudi Otonom | CARLA Benchmark (Hal. 3, 4) | Safe envelope: **delay $\le 100\text{ ms}$** (Hal. 4) | Failure cliff di $150\text{ ms}$ (Hal. 4) | Host CARLA (spesifikasi tidak dilaporkan) |
| **Adaptive PID** (Lee 2025) | Kontrol Longitudinal | Non-linear Mobility (Hal. 3) | Velocity RMSE konvergen over iterasi (Hal. 20) | *tidak dilaporkan* | Host simulasi (spesifikasi tidak dilaporkan) |

---

### Catatan Baseline Internal (Model GTSRB Notebook Kita)
*Sebagai pembanding internal terpisah dari literatur di atas, model yang sudah kita latih di notebook `notebooks/gtsrb_classification.ipynb` mencatat:*
* Arsitektur: **ResNet18** (PyTorch)
* Dataset: **GTSRB** (43 kelas)
* Akurasi Uji: **98.47%**
* ECE Sebelum Kalibrasi: **0.0468**
* ECE Setelah Temperature Scaling ($T=0.566$): **0.0047** (pemangkasan ECE sebesar ~90%)
* *Kebutuhan resource pada deployment ETS2 nanti akan diukur secara empiris di laptop RTX 3050.*
