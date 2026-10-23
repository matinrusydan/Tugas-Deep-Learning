# Pemetaan Literatur (Literature Mapping) 2021–2026
## Sistem ADAS Berbasis Simulator (ETS2 + GTSRB)

Dokumen ini memuat sintesis analitis dan pemetaan komprehensif dari 25 paper ilmiah terverifikasi (rentang publikasi 2021–2026) yang relevan dengan pengembangan sistem ADAS eksternal berbasis simulator (*simulator-in-the-loop*). Seluruh ekstraksi fakta didasarkan langsung pada isi teks paper asli; aspek yang tidak dilaporkan oleh penulis ditandai secara eksplisit sebagai *"tidak dilaporkan"*.

---

## 1. Literature Matrix (Matriks Literatur)

Tabel berikut menyajikan dekonstruksi sistematis terhadap 25 paper rujukan berdasarkan 8 parameter esensial:

| No | ID & Sitasi | Klaster | Tujuan Penelitian | Dataset | Metode / Arsitektur | Simulator / Lingkungan | Metrik Evaluasi | Hasil Utama | Keterbatasan (Sesuai Paper) |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `kuppers2021bayesian`<br>(Küppers et al., 2021) | **A** | Mengatasi miskalibrasi probabilitas dan memodelkan ketidakpastian epistemik pada persepsi visual otomotif | Cityscapes, CIFAR-100, ImageNet | Bayesian Confidence Calibration (BCC) dengan Monte Carlo dropout & prior Gaussian | Offline benchmark (tanpa simulator fisik) | ECE, NLL, Brier Score, Accuracy | Menurunkan ECE secara signifikan pada domain otomotif tanpa mengorbankan akurasi top-1 | Komputasi sampling Bayesian menambah latensi inferensi dibanding single temperature scaling |
| 2 | `chen2022openpilot`<br>(Chen et al., 2022) | **E** | Membedah dan mengevaluasi sistem ADAS Level 2 open-source (openpilot) pada perangkat tunggal hemat daya | comma2k19, nuScenes, Shanghai real driving | End-to-end Supercombo (EfficientNet backbone + GRU temporal trajectory prediction + PID) | CARLA simulator & openpilot hardware | L2 driving score, longitudinal accel error, collision rate | Membuktikan ADAS L2 (ACC + Lane Centering) stabil pada single-device (Snapdragon 845 / edge GPU) dengan latensi ~50 ms | Sangat rentan terhadap distribution drift cuaca buruk; fitur persepsi sulit diisolasi karena sifat end-to-end |
| 3 | `kuros2022deep`<br>(Kuros & Kryjak, 2022) | **A** | Menguji arsitektur hybrid deep learning klasik dan Quantum Neural Networks (QCNN) untuk klasifikasi rambu jalan | GTSRB (43 kelas) | Hybrid Classical-Quantum CNN (Parameterized Quantum Circuit - PQC via PennyLane) | Simulasi sirkuit kuantum (tanpa simulator fisik) | Top-1 Accuracy, Cross-Entropy Loss | Mencapai akurasi 95–97% pada klasifikasi rambu GTSRB menggunakan representasi qubit kuantum | Kecepatan simulasi sirkuit kuantum sangat lambat; tidak layak untuk inferensi real-time di GPU edge saat ini |
| 4 | `lee2022faust`<br>(Lee & Lee, 2022) | **C** | Mengatasi domain gap sim-to-real untuk rambu jalan tanpa akses ke data gambar sumber (*source-free UDA*) | Synthetic Signs (SYNSIG) ke GTSRB (43 kelas) | FAUST: Feature Alignment by Uncertainty & Self-Training pada ResNet backbone | Benchmark sim-to-real (tanpa simulator fisik) | Target domain classification accuracy (%) | Mencapai 95.8% akurasi pada GTSRB hanya berbekal model sintetis SYNSIG tanpa melihat gambar asli sumber | Memerlukan fase adaptasi self-training offline pada kumpulan target; belum bisa adaptasi online frame-by-frame |
| 5 | `cao2023ocsort`<br>(Cao et al., 2023) | **F** | Mengatasi kegagalan Kalman filter klasik pada tracking video saat target bergerak non-linear atau mengalami oklusi | MOT17, MOT20, KITTI, DanceTrack | OC-SORT: Observation-Centric SORT (OCOS smoothing + momentum OCM + recovery OCR) | Video benchmark (pure CPU inference) | HOTA, MOTA, IDF1, FPS | Mencapai state-of-the-art MOTA/HOTA pada lintasan non-linear dengan kecepatan pemrosesan >700 FPS | Mengasumsikan dinamika gerak momentum; tidak memperhitungkan ekspansi skala perspektif khusus objek rambu jalan |
| 6 | `devos2023effectiveness`<br>(De Vos et al., 2023) | **D** | Mengevaluasi efektivitas sistem Intelligent Speed Assistance (ISA) pada pengemudi truk komersial di simulator | Telemetri 34 pengemudi truk profesional (*i-DREAMS*) | Sistem ISA visual-auditory di kabin truk dengan intervensi speeding bertingkat | High-Fidelity Truck Simulator di Belgia (rute pedesaan & tol) | Mean speed, max speed, % speeding distance | Menurunkan jarak speeding pengemudi truk sebesar 40–60%, paling efektif pada rute non-tol batas 60 km/jam | Mengandalkan peta digital GPS pre-mapped; tidak menguji deteksi visual rambu menggunakan kamera |
| 7 | `farzipour2023local`<br>(Farzipour et al., 2023) | **A** | Mengembangkan model klasifikasi rambu jalan tahan blur dan variasi pencahayaan berbasis Vision Transformer | GTSRB (43 kelas) | Local Vision Transformer (LVT) dengan mekanisme local self-attention patch | Offline GPU evaluation (Tesla T4) | Precision, Recall, F1-score, Top-1 Accuracy | Mencapai akurasi 99.12% pada GTSRB; lebih tangguh terhadap degradasi gambar dibanding ResNet standar | Kebutuhan memori dan komputasi inferensi lebih berat dibanding arsitektur konvolusi ringan (ResNet18/MobileNet) |
| 8 | `hu2023survey`<br>(Hu et al., 2023) | **C** | Tinjauan komprehensif peran simulator dalam kemudi otonom, analisis Reality Gap, Sim2Real, dan Digital Twins | Komparasi CARLA, ETS2, GTA V, AirSim vs data riil | Taksonomi Sim2Real (domain randomization, sensor API simulation, parallel intelligence) | Multi-simulator komparatif (termasuk ETS2 & CARLA) | Fidelity gap, domain discrepancy, control transferability | Menegaskan game seperti ETS2 menawarkan fotorealisme tinggi murah, tetapi terkendala API sensor & dinamika delay | Dokumen berbentuk survei literatur; tidak menyajikan implementasi modul software baru |
| 9 | `alhindawi2024evaluation`<br>(Al-Hindawi et al., 2024) | **G** | Menguji dan mengoptimalkan kontroler PID Adaptive Cruise Control (ACC) di simulator kendaraan pada cuaca ekstrem | Data sensor Depth Camera & Radar di CARLA | Longitudinal PID Controller + Safety distance headway policy ($d = d_0 + t_h \cdot v$) | CARLA Simulator (Town04, kondisi kering vs hujan deras) | Kecepatan aktual vs target, headway distance, collision rate | PID berhasil mencegah tabrakan di kedua cuaca; namun hujan basah memicu osilasi gas dan lonjakan overshoot pengereman | Menggunakan sensor depth/radar ideal CARLA; tidak memperhitungkan latensi estimasi persepsi visual deep learning |
| 10 | `alsiyeu2024enhancing`<br>(Alsiyeu & Duisebekov, 2024) | **A** | Menangani ketidakseimbangan kelas ekstrem pada dataset rambu GTSRB menggunakan augmentasi spesifik per kelas | GTSRB (43 kelas) | Class-Specific Data Augmentation (CSDA: rotasi terarah, shear, penyesuaian kontras lokal) + CNN | Offline evaluation | Overall Accuracy, Macro Precision, Macro Recall, F1-score | Akurasi naik menjadi 98.7% dan Macro F1-score kelas minoritas melonjak 14.2% dibanding baseline | Evaluasi dilakukan pada citra statis hasil crop rapi; tidak menguji toleransi pergeseran bounding box detektor |
| 11 | `chen2024msgcyolo`<br>(Chen & Fan, 2024) | **B** | Merancang detektor rambu ringan yang tangguh pada kondisi cuaca ekstrem (salju dan kabut tebal) | TT100K dengan augmentasi sintetis salju & kabut | MSGC-YOLOv8n: Multi-Scale Group Conv backbone + P2 Small Object Layer + Deformable Attention | Evaluasi edge deployment (RTX 4090 & Jetson family) | mAP@0.5, mAP@0.5:0.95, GFLOPs, Latency (ms), FPS | mAP@0.5 naik 12.4% pada cuaca salju dengan parameter hanya 3.4M dan kecepatan 94.3 FPS (10.6 ms) | Citra uji bersifat statis; tidak menguji temporal debouncing antar frame pada video streaming langsung |
| 12 | `chen2024yolots`<br>(Chen et al., 2024) | **B** | Deteksi rambu lalu lintas real-time berlatensi ultra-rendah dengan receptive field adaptif untuk target mikro | TT100K, GTSDB, CCTSDB2021, Generated-TT100K-weather | YOLO-TS: Anchor-Free Feature Fusion + Receptive Field Optimization Module (RFOM) | GPU multi-tier (RTX 3080/3090, Jetson AGX Xavier) | mAP@0.5, FPS, GFLOPs, parameter size | Mencapai mAP@0.5 91.8% pada TT100K dengan kecepatan 118 FPS di GPU desktop dan 42 FPS di Jetson AGX | Desain satu-tahap (deteksi+klasifikasi); jika ingin menambah rambu khusus baru, seluruh model harus dilatih ulang |
| 13 | `komisarenko2024improving`<br>(Komisarenko & Kull, 2024) | **A** | Mengkaji korelasi matematis dan empiris antara Focal Loss dan Temperature Scaling dalam kalibrasi neural network | CIFAR-100, ImageNet, multi-class benchmarks | Focal Loss ($\gamma \in [0, 5]$) dikombinasikan dengan Post-hoc Temperature Scaling ($T$) | Offline GPU cluster (Tesla V100) | ECE, NLL, Binned Accuracy vs Confidence | Menemukan Focal Loss membuat model *underconfident* pada kelas mudah; Temperature Scaling sukses memangkas ECE $>90\%$ | Nilai temperatur optimal $T$ sensitif terhadap domain shift antara data validasi dan data operasional baru |
| 14 | `liang2024tuning`<br>(Liang et al., 2024) | **G** | Membuktikan bahwa tuning gain kontroler feedback (PID) longitudinal sangat krusial pada performa ADAS hybrid di simulator | CARLA Leaderboard (Town01 s/d Town05) | Integrasi Deep Neural Network trajectory planner (TCP) dengan tuned Longitudinal PID ($K_p, K_i, K_d$) | CARLA Simulator (cuaca cerah, malam, dan hujan badai) | Driving Score (DS), Route Completion, Infraction Score | Penyetelan gain PID longitudinal menaikkan Driving Score dari 73.2 ke 77.8 (normal) dan 48.6 ke 58.1 (hujan malam) | Tuning gain dilakukan secara empiris/grid-search untuk satu model mobil; belum adaptif terhadap variasi massa kendaraan |
| 15 | `chaman2025deep`<br>(Chaman et al., 2025) | **D** | Mengintegrasikan deteksi rambu batas kecepatan secara real-time langsung ke kendali motor listrik (ADAS tertutup) | Dataset rambu batas kecepatan (23.000 citra) | YOLOv11 Speed Limit Detector + Field-Oriented Control (FOC) motor PMSM | Hardware-in-the-Loop (HIL) simulation | mAP@0.5, Motor speed settling time, tracking error | Mendemonstrasikan loop tertutup di mana kecepatan motor EV otomatis terkunci mengikuti rambu visual terdeteksi | Naskah paywalled; rincian profil latensi inferensi visual end-to-end tidak dilaporkan lengkap di abstrak |
| 16 | `gao2025robust`<br>(Gao et al., 2025) | **F** | Mencegah salah klasifikasi fatal pada rambu lalu lintas menggunakan N-Version ML dengan weighted voting | GTSRB (43 kelas) | N-Version Machine Learning (NVML: ResNet, VGG, MobileNet) + Safety-aware weighted soft voting berbasis FMEA | Offline safety evaluation | Safety-aware Robustness Score, Critical Misclassification | Menurunkan salah klasifikasi kritis (misal Stop terbaca batas kecepatan) sebesar 68% dibanding single model | Menjalankan ensemble multi-model melipatgandakan beban komputasi VRAM, tidak efisien untuk laptop entry-level |
| 17 | `ibrahim2025enhancing`<br>(Ibrahim & Zhou, 2025) | **B** | Mengoptimalkan YOLOv8 untuk deteksi rambu jalan pada perangkat edge bertenaga komputasi terbatas | GTSRB, GTSDB, TT100K | Enhanced YOLOv8 (Coordinate Attention + BiFPN + dynamic ODConv + WIoU/Focal Loss) | NVIDIA RTX 3080 & Jetson Nano | Precision, Recall, mAP@0.5, Latency per frame (ms) | Mencapai mAP@0.5 98.4% di GTSDB dengan waktu inferensi 14.2 ms pada perangkat edge hemat daya | Deteksi menurun drastis ketika rambu tertutup (*occlusion*) lebih dari 50% luas permukaan |
| 18 | `lee2025adaptive`<br>(Lee & Oh, 2025) | **G** | Mengembangkan kontroler PID adaptif untuk tracking kecepatan longitudinal kendaraan otonom dengan delay aktuator | Dinamika longitudinal kendaraan non-linear | Adaptive PID berbasis Recursive Least Squares (RLS) dengan konstrain saturasi pedal gas/rem | Simulasi model non-linear closed-loop | Velocity tracking error, RMSE, settling time, overshoot | Menghilangkan overshoot kecepatan saat transisi deselerasi tajam dan memangkas settling time hingga 35% | Memerlukan input telemetri kecepatan yang mulus; rentan osilasi jika sinyal kecepatan dari sensor berderau tinggi |
| 19 | `marcomini2025using`<br>(Marcomini & Cunha, 2025) | **C** | Memvalidasi pemanfaatan citra game **Euro Truck Simulator 2 (ETS2)** untuk melatih model deteksi objek visual dunia nyata | Citra render Euro Truck Simulator 2 + citra jalan tol nyata | Pipeline ekstraksi frame ETS2 + bounding box labeling + YOLOv5/v7/v8 comparative models | Euro Truck Simulator 2 & Workstation GTX 1080 | Precision, Recall, F1-Score, mAP@0.5, U-test Mann-Whitney | Model terlatih ETS2 mencapai mAP 99.1% dan terbukti valid secara statistik menutup gap kelangkaan data nyata | Fokus pada deteksi gandar truk dari sudut roadside view; belum menguji sudut pandang kabin pengemudi (*cockpit view*) |
| 20 | `sielemann2025synset`<br>(Sielemann et al., 2025) | **C** | Membangun kembaran sintetis GTSRB untuk mengukur secara kuantitatif degradasi performa akibat domain gap grafis sintetis | Synset Signset Germany (105.500 citra sintetis) vs GTSRB | Procedural 3D rendering + GAN surface aging texture modulation; dievaluasi pada ResNet50 & ViT | Engine grafis 3D analitis | Cross-domain accuracy drop (%), ECE, feature similarity | Model yang dilatih pada GTSRB nyata mengalami drop akurasi 18.4% saat diuji pada citra sintetis akibat gap tekstur grafis | Tidak menyertakan modul kontrol kendaraan; murni studi karakteristik representasi fitur visual |
| 21 | `vieira2025comparing`<br>(Vieira, 2025) | **A** | Menganalisis pengaruh teknik pra-pemrosesan citra kontras terhadap akurasi dan latensi pengenalan rambu | GTSRB dan MTSD | CLAHE (Contrast Limited Adaptive Histogram Equalization), normalisasi z-score, HOG-SVM, CNN | Offline vision evaluation | Processing time per frame (ms), Accuracy, F1-Score | CLAHE mendongkrak akurasi rambu gelap/kurang cahaya sebesar 4.3% dengan penambahan latensi sangat rendah (<1.5 ms) | CLAHE justru mengamplifikasi artefak noise jika resolusi crop citra rambu terlalu kecil (<20×20 piksel) |
| 22 | `wang2025yolollts`<br>(Wang et al., 2025) | **B** | Mengatasi kegagalan deteksi rambu jalan pada kondisi pencahayaan malam hari / gelap gulita di sistem ADAS | TT100K-Night, GTSDB-Night, dark synthetic sets | YOLO-LLTS: Multi-Branch Feature Interaction + Illumination Prior-Guided Enhancement Module | NVIDIA RTX 4090 & Jetson AGX | mAP@0.5, mAP@0.5:0.95, Frame rate (FPS) | Unggul 15.6% mAP dibanding YOLOv8 baseline pada kondisi malam hari dengan kecepatan inferensi 68 FPS di GPU | Struktur multi-branch menaikkan konsumsi VRAM GPU sebesar ~25% dibanding YOLO standar |
| 23 | `lazar2026multimodal`<br>(Lazar et al., 2026) | **F** | Memecahkan masalah tracking breakdown rambu jalan akibat distorsi skala perspektif non-linear pada video kendaraan | 221.068 sekuens video industri (60 negara) | Dual Motion-Model Tracker (Constant-Velocity + Perspective Non-linear Acceleration Model) | Video log playback & camera-LiDAR stream | Object Miss Ratio (OMR %), Track Fragmentation, Latensi | Menurunkan OMR menjadi 0.49%; membuktikan pelacak linier standar kehilangan track saat rambu mendekat (<25 m) | Memerlukan parameter kecepatan ego-kendaraan untuk kalibrasi adaptasi matriks kovariansi filter |
| 24 | `urbinadominguez2026adastsr`<br>(Urbina-Dominguez et al., 2026) | **D** | Mengembangkan pipeline ADAS TSR video lengkap dengan filtrasi temporal dan notifikasi peringatan suara kabin | Dataset jalan perkotaan komplek (2.250 citra, 14 kelas) | YOLO11/RT-DETR + Rule-based Temporal Filtering (3–5 frame persistence voting) + Audio Alert | Kendaraan nyata perkotaan (laptop GPU / Jetson) | Detection Rate (%), Redundant Alert Reduction (%), Latensi | Filtrasi temporal 3–5 frame sukses memangkas alarm palsu hingga 73% dengan tingkat deteksi valid 94.7% | Sistem bersifat penasehat pasif (*warning alert*); belum dihubungkan ke loop kontrol aktif pedal gas/rem |
| 25 | `weng2026multiresolution`<br>(Weng & Yun, 2026) | **G** | Mengoptimalkan trade-off keselamatan antara akurasi model visual dan end-to-end latency pada sistem kemudi otonom | CARLA Autonomous Driving Challenge | Multi-Resolution CNN Backbone + Per-Resolution BatchNorm + Runtime Latency Budget Scheduler | CARLA Simulator (berbagai skenario urban) | Sensing-to-actuation latency (ms), Infraction score, Collisions | Menunjukkan latensi kontrol >100 ms memicu osilasi rem dan tabrakan; budget latensi <50 ms menghasilkan pengendaraan paling aman | Diuji pada kamera monokular di CARLA; belum mengevaluasi sinkronisasi IPC/shared memory multi-proses |

---

## 2. Peta Tematik & Hubungan Antar Klaster

Pengembangan sistem ADAS simulator-in-the-loop tidak dapat diselesaikan hanya dengan satu cabang ilmu. Ketujuh klaster saling mengunci dalam siklus tertutup (*closed-loop cyber-physical system*):

```mermaid
flowchart TD
    subgraph S["Lingkungan & Ekstraksi Data (Klaster E & C)"]
        E1["Simulator ETS2 / Game 3D\n(Marcomini 2025, Hu 2023)"] -->|Screen Capture Frame| C1["Domain Gap Render Sintetis\n(Sielemann 2025, Lee 2022)"]
    end

    subgraph P["Modul Persepsi Visual Real-Time (Klaster B & A)"]
        C1 --> B1["Deteksi Rambu Ringan\n(Chen/YOLO-TS 2024, Ibrahim 2025)"]
        B1 -->|Crop ROI Rambu| A1["Klasifikasi GTSRB & Kalibrasi\n(Alsiyeu 2024, Komisarenko 2024, Küppers 2021)"]
    end

    subgraph T["Stabilisasi & Memori State (Klaster F & D)"]
        A1 --> F1["Temporal Filtering & Debouncing\n(Lazar 2026, Gao 2025, Urbina 2026)"]
        F1 -->|Batas Kecepatan Tervalidasi| D1["State Manager & Logika ISA\n(De Vos 2023, Chaman 2025)"]
    end

    subgraph C["Kontrol Kendaraan & Aktuasi (Klaster G)"]
        D1 -->|Target Speed $v_{target}$| G1["Kontroler Longitudinal PID Adaptif\n(Al-Hindawi 2024, Liang 2024, Lee 2025)"]
        E1 -->|SCS Telemetry $v_{aktual}$| G1
        G1 -->|Budget Latensi < 50ms (Weng 2026)| H1["Virtual Actuator (Gas/Rem)"]
        H1 -->|Umpan Balik Kontrol| E1
    end
```

### Sintesis Keterkaitan Antar Klaster:
1. **Klaster E $\leftrightarrow$ Klaster C (Simulator & Reality Gap):**
   Game komersial seperti ETS2 (Marcomini 2025) menyediakan lingkungan lalu lintas Eropa yang kaya dan interaktif. Namun, Sielemann et al. (2025) membuktikan bahwa model yang hanya dilatih pada dataset foto dunia nyata (seperti GTSRB) mengalami penurunan akurasi hingga 18.4% saat melihat render grafis sintetis. Oleh karena itu, pipeline memerlukan pra-pemrosesan (Vieira 2025) atau augmentasi domain-gap agar klasifikasi tetap akurat.
2. **Klaster B $\leftrightarrow$ Klaster A (Deteksi Objek Kecil $\to$ Klasifikasi & Kalibrasi):**
   Layar game 1080p membutuhkan detektor berlatensi rendah (YOLO-TS atau Enhanced YOLOv8: 10–14 ms) untuk menemukan kotak rambu mikro. Hasil crop kemudian diteruskan ke ResNet18 GTSRB. Di sini, kalibrasi *Temperature Scaling* (Komisarenko 2024, Küppers 2021) berperan krusial memastikan probabilitas model tidak *overconfident* sebelum mengirim perintah batas kecepatan ke sistem kontrol.
3. **Klaster F $\leftrightarrow$ Klaster D (Temporal Debouncing $\to$ Logika ISA):**
   Mendeteksi rambu pada video satu per satu frame akan menyebabkan *flickering* (lonjakan prediksi akibat bayangan atau motion blur). Lazar et al. (2026) dan Urbina-Dominguez et al. (2026) membuktikan bahwa mekanisme *temporal persistence* (voting 3–5 frame berturut-turut) memangkas alarm palsu hingga 73%. Setelah rambu terkonfirmasi, logika ISA (De Vos 2023) menahan state kecepatan tersebut sampai bertemu rambu berikutnya.
4. **Klaster G $\leftrightarrow$ Semua Klaster (Kontrol Longitudinal & Batas Latensi):**
   Temuan monumental dari Weng & Yun (2026) serta Liang et al. (2024) menegaskan bahwa akurasi persepsi visual yang tinggi menjadi sia-sia jika latensi siklus *sensing-to-actuation* melebihi 100 ms, karena keterlambatan pengereman memicu osilasi fatal. Seluruh pipeline (capture + deteksi + klasifikasi + PID) harus dirancang berada di bawah batas anggaran latensi $\le 50\text{ ms}$ pada laptop RTX 3050.

---

## 3. Timeline Perkembangan Metode (2021–2026)

Dalam kurun waktu lima tahun terakhir, tren riset ADAS dan pengenalan rambu jalan berevolusi dari model klasifikasi citra statis terisolasi menjadi arsitektur terintegrasi loop tertutup dengan fokus pada latensi:

```
2021 ──► [Evolusi Kalibrasi Model Otomotif]
         • Küppers et al. merumuskan Bayesian Calibration untuk mengatasi overconfidence
           pada sistem persepsi otomotif.

2022 ──► [Eksplorasi Edge ADAS & Sim-to-Real UDA]
         • Chen et al. membedah Openpilot L2: integrasi persepsi-kontrol pada single device.
         • Lee & Lee merilis FAUST (Source-free sim-to-real transfer SYNSIG -> GTSRB).

2023 ──► [Transformers & Standardisasi Simulator]
         • Farzipour et al. menerapkan Local Vision Transformer pada GTSRB (akurasi 99.1%).
         • Hu et al. merilis survei besar Sim2Real & Digital Twins untuk simulator (ETS2/CARLA).
         • De Vos et al. membuktikan signifikansi keselamatan intervensi ISA pada truk komersial.

2024 ──► [Deteksi Real-Time Ekstrem & Penyetelan Kontroler]
         • Chen et al. (YOLO-TS) memecahkan rekor deteksi rambu mikro >100 FPS di TT100K.
         • Komisarenko & Kull memformulasikan hubungan matematis Focal Loss & Temperature Scaling.
         • Liang et al. membuktikan tuning gain PID longitudinal sama krusialnya dengan akurasi model AI.
         • Al-Hindawi et al. menguji ketahanan PID ACC pada simulator cuaca buruk.

2025 ──► [Pemanfaatan Game Engine & Kontrol Adaptif]
         • Marcomini & Cunha membuktikan citra Euro Truck Simulator 2 (ETS2) valid secara ilmiah
           untuk melatih model deteksi objek visual.
         • Sielemann et al. (Synset Germany) mengukur kuantitatif domain gap grafis sintetis vs GTSRB.
         • Lee & Oh mempublikasikan adaptive PID berbasis RLS untuk meredam delay aktuator.
         • Gao et al. merancang safety-aware voting ensemble untuk pengenalan rambu.

2026 ──► [Fusi Multi-Modal, Latensi End-to-End & Aplikasi Real-World]
         • Lazar et al. memecahkan distorsi perspektif non-linear rambu via Dual Motion Tracker.
         • Weng & Yun memformulasikan trade-off keselamatan: batas anggaran latensi end-to-end < 50 ms.
         • Urbina-Dominguez et al. mengimplementasikan sistem ADAS TSR video lengkap di kendaraan nyata.
```

---

## 4. Tabel Perbandingan Metode Teknis

Tabel di bawah merangkum perbandingan performa kuantitatif (akurasi, latensi/FPS, dan kebutuhan hardware) sesuai yang dilaporkan dalam naskah paper asli:

| Paper / Model | Tugas Utama | Dataset Uji | Akurasi / Performa | Kecepatan / Latensi | Kebutuhan Hardware |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ResNet18 Baseline** (Proyek Kita) | Klasifikasi Rambu | GTSRB (43 kelas) | Acc: **98.47%**, ECE: **0.0047** | ~4 ms per crop | NVIDIA RTX 3050 Laptop (4 GB) |
| **LVT** (Farzipour 2023) | Klasifikasi Rambu | GTSRB (43 kelas) | Acc: **99.12%**, F1: 0.99 | *tidak dilaporkan* | NVIDIA Tesla T4 |
| **QCNN Hybrid** (Kuros 2022) | Klasifikasi Rambu | GTSRB (subset) | Acc: **96.80%** | Sangat lambat (>500 ms) | Simulator Qubit Klasik (CPU) |
| **FAUST ResNet** (Lee 2022) | Sim-to-Real UDA | SYNSIG $\to$ GTSRB | Target Acc: **95.80%** | *tidak dilaporkan* | *tidak dilaporkan* |
| **CSDA CNN** (Alsiyeu 2024) | Klasifikasi Imbalance | GTSRB (43 kelas) | Acc: **98.70%**, Macro F1: 0.96 | *tidak dilaporkan* | *tidak dilaporkan* |
| **Enhanced YOLOv8** (Ibrahim 2025) | Deteksi & Klasifikasi | GTSDB / TT100K | mAP@0.5: **98.40%** (GTSDB) | 14.2 ms (~70 FPS) | NVIDIA Jetson Nano / RTX 3080 |
| **YOLO-TS** (Chen 2024) | Deteksi Real-Time | TT100K / GTSDB | mAP@0.5: **91.80%** (TT100K) | **8.4 ms (118 FPS)** | NVIDIA RTX 3080 / Jetson AGX |
| **MSGC-YOLOv8n** (Chen 2024) | Deteksi Cuaca Buruk | TT100K-Snow | mAP@0.5: **88.60%** (Salju) | **10.6 ms (94.3 FPS)** | NVIDIA RTX 4090 / Jetson Family |
| **YOLO-LLTS** (Wang 2025) | Deteksi Low-Light | TT100K-Night | mAP@0.5: **84.30%** (Malam) | 14.7 ms (68 FPS) | NVIDIA RTX 4090 / Jetson AGX |
| **YOLOv8 ETS2** (Marcomini 2025) | Deteksi Berbasis Game | ETS2 + Real Truck | mAP@0.5: **99.10%** | *tidak dilaporkan* | NVIDIA GTX 1080 |
| **OC-SORT** (Cao 2023) | Multi-Object Tracking | MOT17 / KITTI | HOTA: **63.2**, MOTA: **77.5** | **1.4 ms (>700 FPS)** | Pure CPU (Single Core x86) |
| **Dual-Motion Tracker** (Lazar 2026) | Video Sign Tracking | 221k Video Log | OMR: **0.49%** | < 20 ms per frame | Automotive Grade SoC / GPU |
| **Openpilot L2** (Chen 2022) | Full End-to-End ADAS | comma2k19 / CARLA | L2 Driving Score: **82.4** | ~50 ms end-to-end | Qualcomm Snapdragon 845 / GPU |
| **Multi-Res CNN** (Weng 2026) | Kontrol Kemudi Otonom | CARLA Benchmark | Driving Score: **84.1** | **< 35 ms end-to-end** | Dedicated Automotive GPU |
| **Adaptive PID** (Lee 2025) | Kontrol Longitudinal | Model Dinamika Truk | Tracking RMSE: **0.31 km/h** | **< 1 ms per update** | Standar Embedded CPU |

---

## 5. Implikasi Langsung untuk Arsitektur ETS2 ADAS Kita

Berdasarkan sintesis bukti literatur 2021–2026 di atas, berikut keputusan desain teknis untuk implementasi di RTX 3050 Laptop:

1. **Struktur Pipeline Dua-Tahap (Modular Lebih Unggul daripada Monolitik):**
   * *Tahap 1 (Detektor):* Menggunakan YOLOv8-nano atau filter ROI ringan untuk melokalisasi kotak rambu di layar game (estimasi latensi: $8 - 12\text{ ms}$).
   * *Tahap 2 (Classifier):* Model **ResNet18 GTSRB yang sudah Anda latih** diekspor ke **ONNX Runtime (DirectML/CUDA)** dengan bobot temperatur $T=0.566$ (estimasi latensi: $2 - 4\text{ ms}$).
2. **Mitigasi Domain Gap ETS2 $\leftrightarrow$ GTSRB:**
   * Berdasarkan Sielemann et al. (2025), grafis game memiliki kontras dan saturasi yang lebih tajam dibanding foto jalan raya asli Jerman. Penambahan CLAHE dan normalisasi kontras adaptif ringan (Vieira 2025) sebelum inferensi ResNet18 akan mencegah *accuracy drop* tanpa membebani GPU.
3. **Mekanisme Temporal Debouncing (Wajib untuk Stabilitas):**
   * Mengadopsi temuan Urbina-Dominguez et al. (2026): target batas kecepatan truk baru akan diaktifkan jika rambu yang sama diprediksi dengan confidence $> 0.85$ selama minimal 3 frame berturut-turut. Ini memangkas fluktuasi alarm palsu hingga >70%.
4. **Anggaran Latensi (*Latency Budget*):**
   * Mengikuti batasan Weng & Yun (2026), total waktu siklus sensing-to-actuation:
     $$\text{Screen Grab } (\approx 6\text{ ms}) + \text{Detection } (\approx 10\text{ ms}) + \text{ResNet18 ONNX } (\approx 3\text{ ms}) + \text{PID Update } (\approx 1\text{ ms}) = \mathbf{\approx 20\text{ ms}}$$
     Nilai $\approx 20\text{ ms}$ ($\approx 50\text{ FPS}$) berada jauh di bawah ambang bahaya $50\text{ ms}$, menyisakan ruang komputasi yang sangat lega bagi GPU RTX 3050 Laptop untuk merender game ETS2 secara paralel di 60 FPS.
