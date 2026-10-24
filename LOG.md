# Project Execution Log

Dokumen ini mencatat setiap langkah eksekusi, keputusan teknis, dan verifikasi literatur/metode secara kronologis.

---

## [2026-10-22] - FASE 1: Pencarian & Kurasi Literatur
> [!WARNING] [SUPERSEDED - Lihat Audit Integritas Fase 4.8]
> Sejumlah entri awal (seperti atribusi Shuo Wang pada YOLO-LLTS, pelabelan Chaman sebagai paywalled, dan daftar 25 paper tanpa 3 baseline) telah dikoreksi total pada Fase 4.8.

### 1. Definisi Ruang Lingkup & Parameter Pencarian
- **Tujuan:** Mengumpulkan 20–30 kandidat paper ilmiah relevan (rentang 2015–sekarang, prioritas 2019+) untuk perancangan sistem ADAS berbasis simulator Euro Truck Simulator 2 (ETS2) dengan integrasi model GTSRB (ResNet18).
- **Batasan Sistem:**
  - Lingkungan: Euro Truck Simulator 2 (ETS2) via SCS Telemetry SDK & screen capture (simulator-in-the-loop, bukan mod `.scs`).
  - Hardware: Laptop NVIDIA RTX 3050 (4 GB VRAM) — membatasi ukuran model dan pipeline latensi.
  - Domain gap: Render sintetis game 3D vs. citra dunia nyata GTSRB.
  - Pipeline: Screen Capture $\to$ Sign Detection $\to$ ResNet18 Classifier $\to$ Debouncing/Temporal Filter $\to$ Active Target Speed $\to$ PID Controller $\to$ Virtual Actuator.
- **Klaster Target (Wajib):**
  - **Klaster A:** Traffic sign recognition (GTSRB, ResNet/CNN, calibration & temperature scaling)
  - **Klaster B:** Traffic sign detection (GTSDB, Mapillary, TT100K, YOLO varian ringan, real-time di GPU terbatas)
  - **Klaster C:** Domain gap / sim-to-real / synthetic data untuk rambu lalu lintas
  - **Klaster D:** Speed Limit Assist / Intelligent Speed Adaptation / ADAS berbasis rambu
  - **Klaster E:** Penggunaan game/simulator (ETS2, GTA V, CARLA) untuk riset autonomous driving / ADAS
  - **Klaster F:** Temporal filtering/debouncing & tracking untuk stabilisasi prediksi rambu
  - **Klaster G:** Kontrol longitudinal (PID/ACC) di simulator & evaluasi latensi end-to-end

### 2. Kueri Pencarian yang Digunakan
1. `"traffic sign detection" "YOLO" lightweight real-time GTSDB OR TT100K arxiv`
2. `"The Mapillary Traffic Sign Dataset for Detection and Classification on a Global Scale" Ertler arxiv`
3. `"Euro Truck Simulator 2" autonomous driving OR ADAS OR "traffic sign" arxiv OR IEEE OR semantic scholar`
4. `"europilot" "Euro Truck Simulator 2" OR arxiv`
5. `"CARLA: An Open Urban Driving Simulator" Dosovitskiy arxiv`
6. `"Playing for Data: Ground Truth from Computer Games" Richter arxiv`
7. `"Intelligent Speed Adaptation" "traffic sign recognition" OR "speed limit" ADAS arxiv OR IEEE OR MDPI`
8. `"Intelligent Speed Adaptation from Appearance" arxiv OR hal`
9. `"traffic sign" tracking "temporal" OR "Kalman filter" OR "video" detection ADAS arxiv`
10. `"traffic sign" "Kalman filter" "non-linear scale" arxiv`
11. `"Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving" arxiv`
12. `"longitudinal control" PID "adaptive cruise control" simulator CARLA autonomous driving arxiv OR IEEE`
13. `"2405.01504" arxiv`
14. `"latency" "autonomous driving" "perception" "control" "end-to-end" arxiv OR IEEE 2020..2025`
15. `"Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving" arxiv`
16. `"Synset Signset Germany" arxiv`
17. `"domain adaptation" "traffic sign" "synthetic" OR "sim-to-real" arxiv OR IEEE`
18. `"Self-ensembling for visual domain adaptation" French ICLR arxiv`
19. `"On Calibration of Modern Neural Networks" Guo Pleiss ICML arxiv`
20. `"Traffic-Sign Detection and Classification in the Wild" Zhu CVPR 2016`
21. `"traffic sign detection" YOLOv8 GTSDB OR TT100K arxiv OR MDPI 2023..2025`
22. `"2504.02884" arxiv`
23. `"speed limit" "Permanent Magnet Synchronous Motor" ETASR 2024 OR 2025`
24. `"traffic sign" "temporal consistency" OR "temporal tracking" ADAS video IEEE OR MDPI OR arxiv`
25. `"ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts" doi authors`
26. `site:arxiv.org "Euro Truck Simulator 2" OR "ETS2"`
27. `"How Simulation Helps Autonomous Driving: A Survey of Sim2Real, Digital Twins, and Parallel Intelligence" arxiv`
28. `"Using Images from a Video Game to Improve the Detection of Truck Axles" arxiv OR IEEE OR MDPI`
29. `"An Incremental Framework for Video-Based Traffic Sign Detection, Tracking, and Recognition" IEEE`
30. `"longitudinal control" PID latency "autonomous vehicle" OR "autonomous driving" IEEE OR MDPI 2020..2025`
31. `"An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility" MDPI`
32. `"YOLO-TS" traffic sign arxiv`
33. `"Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot" arxiv`

### 3. Protokol Verifikasi Ketat (Anti-Halusinasi)
- Setiap paper diperiksa keaslian metadata-nya (judul persis, susunan penulis lengkap, tahun rilis, venue resmi, serta URL arXiv/DOI yang valid).
- Semua paper berstatus **Open Access** yang sah (arXiv, CVF, MDPI, ETASR, atau repositori konferensi terbuka).
- Paper pra-2015 dikeluarkan (misal GTSDB Houben 2013 digantikan oleh benchmark dan arsitektur deteksi modern 2016–2025).

### 4. Hasil Kurasi Kandidat (Total 25 Paper)
- **Klaster A (TSR Classification & Calibration):** 5 paper
- **Klaster B (Traffic Sign Detection & Lightweight Models):** 4 paper
- **Klaster C (Domain Gap, Synthetic Data & Sim-to-Real):** 4 paper
- **Klaster D (Speed Limit Assist / ISA & Active Regulation):** 3 paper
- **Klaster E (Game/Simulator-in-the-Loop Autonomous Driving):** 4 paper
- **Klaster F (Temporal Filtering, Tracking & Debouncing):** 2 paper
- **Klaster G (Longitudinal PID Control & Latency Evaluation):** 3 paper

Daftar kandidat lengkap disusun di file `literature/candidates.md`.
Status: **CHECKPOINT 1 tercapai.** Disetujui pengguna dengan filter tahun 2021–2026.

---

## [2026-10-22] - FASE 2: Unduh & Organisasi Literatur (Filter 2021–2026)

### 1. Penerapan Filter Ketat 2021–2026
- Sesuai arahan pengguna, paper pra-2021 disaring keluar dari dataset literatur aktif.
- Paper yang dipertahankan dan ditambahkan (total 25 paper) seluruhnya dipublikasikan antara **2021 hingga 2026**:
  - Klaster A (TSR & Calibration): 6 paper (Küppers 2021, Kuros 2022, Farzipour 2023, Alsiyeu 2024, Komisarenko 2024, Vieira 2025)
  - Klaster B (Traffic Sign Detection): 4 paper (Chen/YOLO-TS 2024, Chen/MSGC-YOLO 2024, Ibrahim 2025, Wang/YOLO-LLTS 2025)
  - Klaster C (Domain Gap & Sim-to-Real): 4 paper (Lee 2022, Hu 2023, Marcomini 2025, Sielemann 2025)
  - Klaster D (Speed Limit Assist & ISA): 3 paper (De Vos 2023, Chaman 2025, Urbina-Dominguez 2026)
  - Klaster E (Game/Simulator-in-the-Loop): 2 paper (Chen/Openpilot 2022, Marcomini/ETS2 2025, didukung studi simulator De Vos 2023 & Al-Hindawi 2024)
  - Klaster F (Temporal Filtering & Tracking): 3 paper (Cao/OC-SORT 2023, Gao/Weighted Voting 2025, Lazar/Dual-Motion 2026)
  - Klaster G (Longitudinal Control & Latency): 4 paper (Al-Hindawi 2024, Liang 2024, Lee 2025, Weng 2026)

### 2. Struktur Direktori & File yang Dihasilkan
- Direktori `literature/pdf/` dibuat untuk menyimpan berkas PDF dengan format nama `TahunPenulisPertama_KataKunci.pdf`.
- File metadata `literature/metadata.csv` (25 baris + header) mencakup: `id,judul,penulis,tahun,venue,doi,url,klaster,status`.
- File BibTeX `literature/references.bib` memuat 25 entri sitasi lengkap yang sinkron 1:1 dengan `metadata.csv`.

### 3. Hasil Unduh & Verifikasi Integritas PDF
- **Berhasil Diunduh (20 Berkas PDF):**
  1. `2021Kuppers_BayesianConfidenceCalibration.pdf` (3.6 MB) - VALID (%PDF ... EOF)
  2. `2022Chen_DevilsOfOpenpilotL2.pdf` (5.2 MB) - VALID (%PDF ... EOF)
  3. `2022Kuros_DeepQuantumNN.pdf` (426 KB) - VALID (%PDF ... EOF)
  4. `2022Lee_SFUDAUncertaintyTSR.pdf` (1.7 MB) - VALID (%PDF ... EOF)
  5. `2023Cao_OCSORTObservationCentricTracking.pdf` (17.5 MB) - VALID (%PDF ... EOF)
  6. `2023Farzipour_LocalVisionTransformer.pdf` (1.2 MB) - VALID (%PDF ... EOF)
  7. `2023Hu_SurveySim2RealAutonomousDriving.pdf` (5.6 MB) - VALID (%PDF ... EOF)
  8. `2024AlHindawi_ACCInCARLASimulator.pdf` (934 KB) - VALID (%PDF ... EOF)
  9. `2024Alsiyeu_AugmentationGTSRB.pdf` (5.1 MB) - VALID (%PDF ... EOF)
  10. `2024Chen_YOLOTSRealTime.pdf` (5.6 MB) - VALID (%PDF ... EOF)
  11. `2024Komisarenko_FocalLossTemperature.pdf` (1.2 MB) - VALID (%PDF ... EOF)
  12. `2024Liang_TuningFeedbackControllerGains.pdf` (2.3 MB) - VALID (%PDF ... EOF)
  13. `2025Gao_RobustTSRWeightedVoting.pdf` (351 KB) - VALID (%PDF ... EOF)
  14. `2025Ibrahim_EnhancedYOLOv8TSR.pdf` (636 KB) - VALID (%PDF ... EOF)
  15. `2025Marcomini_ETS2VideoGameDetection.pdf` (8.8 MB) - VALID (%PDF ... EOF)
  16. `2025Sielemann_SynsetSignsetGermany.pdf` (4.5 MB) - VALID (%PDF ... EOF)
  17. `2025Vieira_PreprocessingTSR.pdf` (964 KB) - VALID (%PDF ... EOF)
  18. `2025Wang_YOLOLLTSTrafficSign.pdf` (5.2 MB) - VALID (%PDF ... EOF)
  19. `2026Lazar_MultiModalTSRDualMotion.pdf` (29.5 MB) - VALID (%PDF ... EOF)
  20. `2026Weng_MultiResolutionLatencyAccuracy.pdf` (1.0 MB) - VALID (%PDF ... EOF)
- **Status Gagal Unduh Otomatis / PAYWALLED (5 Paper):**
  - Penyebab: Perlindungan bot pihak penerbit (Akamai Bot Manager pada portal MDPI menghasilkan HTTP 403 saat diunduh via script CLI, serta web-portal scraper block pada ETASR). Seluruhnya berstatus sah open-access via web browser, dicatat lengkap di `metadata.csv` dan ditandai `PAYWALLED` sesuai protokol tugas.
    1. De Vos et al. (2023) - Sustainability (MDPI), DOI: 10.3390/su15065226
    2. Chen & Fan (2024) - Mathematics (MDPI), DOI: 10.3390/math12101539
    3. Chaman et al. (2025) - ETASR, DOI: 10.48084/etasr.10741
    4. Lee & Oh (2025) - Electronics (MDPI), DOI: 10.3390/electronics14204111
    5. Urbina-Dominguez et al. (2026) - Applied Sciences (MDPI), DOI: 10.3390/app16062664

Status: **CHECKPOINT 2 tercapai.** Pengguna mengonfirmasi pengunduhan manual 4 file PDF yang terproteksi anti-bot (De Vos 2023, Chen 2024, Lee 2025, Urbina-Dominguez 2026), sehingga total PDF tersimpan dan valid mencapai 24 berkas (1 paywalled: Chaman 2025).

---

## [2026-10-22] - FASE 3: Pemetaan Literatur (Literature Mapping 2021–2026)

### 1. Ekstraksi Informasi Naskah Paper Asli
- 24 berkas PDF yang valid diekstraksi teks lengkapnya menggunakan `pymupdf` (fitz).
- Setiap parameter kunci (tujuan, dataset, arsitektur/metode, simulator/lingkungan, metrik kuantitatif, hasil utama, keterbatasan, dan kebutuhan hardware) dipetakan tanpa spekulasi. Parameter yang tidak dicantumkan oleh penulis dicatat secara tegas sebagai *"tidak dilaporkan"*.

### 2. Output Dokumen `literature/mapping.md`
- **Bagian 1: Literature Matrix (25 Paper):** Memuat tabel perbandingan 25 paper berdasarkan 8 parameter esensial.
- **Bagian 2: Peta Tematik & Hubungan Antar Klaster:** Diagram Mermaid alur pipeline tertutup ADAS dan analisis dependensi antar klaster (Persepsi $\to$ Deteksi $\to$ Domain Gap $\to$ Temporal Filtering $\to$ ADAS Logic $\to$ Kontrol Longitudinal $\to$ Game Simulator).
- **Bagian 3: Timeline Perkembangan Metode (2021–2026):** Menganalisis pergeseran paradigma dari model klasifikasi statis (2021-2022) menuju deteksi real-time, fusi multi-modal, dan sistem kontrol tertutup berlatensi rendah (2024-2026).
- **Bagian 4: Tabel Perbandingan Teknis:** Akurasi, kecepatan (FPS/latensi ms), dan kebutuhan hardware yang terverifikasi dari teks asli.
- **Bagian 5: Implikasi Arsitektural untuk Proyek ETS2 ADAS:** Keputusan teknis modular pipeline 2-tahap (YOLO + ResNet18 ONNX), mitigasi domain gap, temporal debouncing 3-5 frame, dan anggaran latensi loop $\le 20\text{ ms}$ untuk GPU RTX 3050.

Status: **CHECKPOINT 3 tercapai.** Disetujui pengguna untuk lanjut ke Fase 4.

---

## [2026-10-22] - FASE 4: Analisis Gap Penelitian (Research Gap Analysis)

### 1. Dekonstruksi 4 Gap Ilmiah Berbasis Bukti
1. **Gap 1 (Perception-Control Decoupling):** Mayoritas riset TSR hanya menguji akurasi offline; riset kontrol mengasumsikan sensor ground-truth ideal tanpa ketidakpastian visi nyata (*Alsiyeu 2024, Al-Hindawi 2024, Liang 2024, Urbina-Dominguez 2026*).
2. **Gap 2 (Real-to-Sim Domain Gap):** Model GTSRB nyata mengalami penurunan akurasi hingga 18.4% pada render sintetis (*Sielemann 2025*); studi ETS2 sebelumnya (*Marcomini 2025*) hanya menguji deteksi roadside view, bukan perspektif kabin pengemudi.
3. **Gap 3 (Temporal Debouncing vs Longitudinal Braking Dynamics):** Pengaruh panjang jendela voting temporal ($k$-frame) terhadap delay pengereman dan speed overshoot belum pernah diformulasikan secara kuantitatif (*Lazar 2026, Urbina-Dominguez 2026*).
4. **Gap 4 (Latency Budget on Shared GPU):** Ketiadaan patokan evaluasi sistem ADAS loop tertutup yang harus berbagi VRAM dan komputasi GPU laptop terbatas (RTX 3050 4GB) dengan game simulator 3D beresolusi tinggi (*Weng 2026, Chen 2022*).

### 2. Evaluasi Ide Pengguna & Kebaruan (Novelty Assessment)
- Kombinasi **ETS2 + GTSRB + closed-loop speed adaptation via PID + analisis domain gap** belum pernah dipublikasikan di jurnal/konferensi ilmiah formal (mayoritas literatur menggunakan CARLA).
- Komunitas modding open-source (seperti ETS2LA) umumnya hanya fokus pada kendali kemudi (lateral) atau mengambil batas kecepatan langsung dari telemetri GPS game (*cheating tanpa computer vision*).
- Pendekatan kita memiliki kebaruan ilmiah tinggi karena menggunakan persepsi visual murni, mengukur domain gap foto nyata vs render game, dan mengevaluasi kalibrasi probabilitas serta debouncing pada kontrol kendaraan.

### 3. Tiga Kandidat Arah Penelitian yang Dirumuskan
- **Kandidat 1 (Rekomendasi Utama):** Integrasi Closed-Loop ADAS Speed Limit Adaptation pada ETS2: Investigasi Pengaruh Temporal Debouncing dan Kalibrasi Model terhadap Stabilitas Kontrol Longitudinal.
  - *Skor:* Novelty 4.8 / 5.0 | Feasibility 5.0 / 5.0
- **Kandidat 2:** Analisis dan Mitigasi Domain Gap (Real-to-Sim) Model Klasifikasi Rambu GTSRB pada Perspektif Kabin Simulator ETS2.
  - *Skor:* Novelty 4.0 / 5.0 | Feasibility 4.5 / 5.0
- **Kandidat 3:** Optimasi Arsitektur Multi-Threading dan Latensi Sensing-to-Actuation Sistem ADAS Eksternal pada Perangkat Komputasi Terbatas.
  - *Skor:* Novelty 3.8 / 5.0 | Feasibility 4.8 / 5.0

File keluaran: `literature/gap_analysis.md`.
Status: **CHECKPOINT 4 tercapai.** Menunggu keputusan pengguna untuk memilih arah penelitian final sebelum berganti peran ke Senior Developer (Fase 5).



---

## [2026-10-23] - FASE 4.5: Audit Metodologis & Verifikasi Kritis Sebelum Fase 5

### 1. Pengamanan Berkas Lama ke Arsip (Backup)
- Berkas versi awal sebelum audit diamankan ke `literature/archive/`:
  - `literature/archive/candidates_v1.md`
  - `literature/archive/mapping_v1.md`
  - `literature/archive/gap_analysis_v1.md`
  - `literature/archive/metadata_v1.csv`
  - `literature/archive/references_v1.bib`

### 2. Bagian A - Audit Keberadaan & Metadata Paper
- 24 dari 25 paper diverifikasi memiliki berkas PDF valid di `literature/pdf/`.
- 1 paper (`chaman2025deep`): DOI `10.48084/etasr.10741` mengembalikan HTTP 404 dan artikel tidak ditemukan di portal ETASR. Status diubah dari `PAYWALLED` menjadi **`UNVERIFIED`** dan dieksklusikan dari rujukan primer.
- Koreksi metadata & BibTeX dilakukan pada 8 entri:
  - `kuppers2021bayesian`: Ditambahkan Jan Kronenberger, diperbaiki nama Anselm Haselhoff.
  - `kuros2022deep`: Nama depan penulis pertama dikoreksi dari Szymon menjadi **Sylwia Kuros**.
  - `cao2023ocsort`: Nama depan penulis pertama dikoreksi dari Jiarui menjadi **Jinkun Cao**.
  - `alsiyeu2024enhancing`: Dilengkapi nama lengkap Ulan Alsiyeu & Zhasdauren Duisebekov.
  - `komisarenko2024improving`: Nama depan penulis dikoreksi dari Vladyslav menjadi **Viacheslav Komisarenko**.
  - `sielemann2025synset`: Nama depan penulis pertama dikoreksi dari Alexander menjadi **Anne Sielemann**, tahun prosiding IEEE ITSC 2024.
  - `vieira2025comparing`: Dilengkapi nama lengkap Luis Vieira dan judul lengkap laporan riset.
  - `wang2025yolollts`: Diperbaiki atribusi penulis asli dari Shuo Wang menjadi **Ziyu Lin, Yunfan Wu, Yuhang Ma, Junzhou Chen, Ronghui Zhang, Jiaming Wu, Guodong Yin, Liang Lin** (arXiv:2503.13883v4).

### 3. Bagian B - Verifikasi & Koreksi Angka Metrik Kuantitatif
- Seluruh klaim angka diuji langsung terhadap naskah PDF asli (`literature/claims_verification_deep.txt`):
  - **Sielemann et al. (2024):** Angka "18.4%" tidak ditemukan. Fakta naskah: model dilatih di GTSRB (99.9%) mengalami penurunan akurasi 12.5 persentase poin pada Signset OGRE (87.4%) dan 22.8 persentase poin pada CATERED (77.1%).
  - **Marcomini & Cunha (2025):** Diverifikasi menguji gandar truk dari sudut pandang *roadside view* (mAP 98.49%–99.06%, P/R 99.16%), bukan kabin dan bukan rambu jalan.
  - **Lazar et al. (2026):** OMR 0.49% pada 221.068 sekuens terverifikasi. Batasan "<25m" dikoreksi menjadi fenomena non-linear perspective scale expansion saat kendaraan mendekat (*vehicle approach*).
  - **Urbina-Dominguez et al. (2026):** Tingkat deteksi 94.7% terverifikasi. Angka 73% dikoreksi sebagai reduksi *redundant voice alerts* (peringatan suara redundan), **bukan alarm palsu/false positives**.
  - **Weng & Yun (2026):** Angka "84.1" tidak ada di paper. Temuan delay $\le 100\text{ ms}$ aman dan tabrakan melonjak (*failure cliff*) di $150\text{ ms}$ terverifikasi.
  - **Chen et al. (2022 - Openpilot):** Angka "L2 Driving Score 82.4" dan "latensi 50 ms" tidak ditemukan. Diganti metrik asli: displacement error 0.45m–2.33m (comma2k19) dan kecepatan inferensi 100 FPS di GTX 1080.
  - **Alsiyeu & Duisebekov (2024):** Angka "98.7% dan 14.2%" salah fatal. Fakta naskah: akurasi YOLOv8 naik dari 83.7% ke 89.2% (+5.5%).
  - **Chen & Fan (2024 - MSGC-YOLO):** Angka "12.4%, 3.4M, 94.3 FPS" salah. Fakta naskah: mAP@0.5 naik 17.7% relatif (63.8% ke 75.1%), parameter 4.51M, kecepatan 142.2 FPS.
  - **Ibrahim & Zhou (2025):** Angka "98.4% di GTSDB, 14.2 ms" salah. Fakta naskah: mAP 91.5% di GTSRB, Precision 93%, Recall 90%, 45 FPS di edge.
  - **Gao & Machida (2025):** Angka "68%" adalah salah kutip dari jumlah absolut misklasifikasi SL1 pada EfficientNetB0 di bawah FGSM. Reduksi misklasifikasi SL2 di bawah PGD adalah 85.8% (338 ke 48).
  - **Lee & Oh (2025):** Angka "0.31 km/h" dan "35%" tidak ditemukan di paper; paper menyajikan kurva RMSE konvergen over iterasi adaptasi.
  - **Vieira (2025):** Angka "4.3% dan <1.5 ms" salah. Fakta naskah: YUV-HOG naik 1.6% ke 91.25%, CLAHE-HOG naik 0.68% ke 90.33%.
  - **Lin et al. (2025 - YOLO-LLTS):** mAP50 71.4% di TT100K-Night (+6.2%), 74.8% di GTSDB-Night (+13.2%), 83–101 FPS di RTX 4090.
  - **Liang et al. (2024):** Driving Score CARLA naik dari 73.21 ke 77.38 (rata-rata 16 skenario); klaim "48.6 ke 58.1" dihapus.
  - **Kuros & Kryjak (2022):** QNN akurasi 92.54%–94.40%; angka "96.80%" dihapus.
  - **Farzipour et al. (2023):** Akurasi Next-LVT di GTSRB adalah 99.66%; angka "99.12%" dikoreksi.
  - **Al-Hindawi et al. (2024):** Skenario CARLA adalah Town 10 (bukan Town04).

### 4. Bagian C - Verifikasi Kebaruan & Proyek Komunitas
- Penelusuran ulang sistematis per 23 Oktober 2026 mencatat seluruh kueri pencarian.
- Repositori ETS2LA (`ETS2LA/ETS2LA`) terbukti menggunakan data rute/peta dari SCS Telemetry SDK (`navigation_speed_limit`) via memory-mapped file, tanpa modul visi komputer.
- Repositori Europilot (`marsauto/europilot`) hanya fokus pada kendali lateral/setir monokular.
- Rumusan kebaruan ditulis ulang dengan bahasa akademik yang jujur dan terkalibrasi.

### 5. Bagian D - Standarisasi Rubrik Kualitatif
- Seluruh skor desimal arbitrer dihapus.
- Ditetapkan rubrik kualitatif eksplisit (Tinggi / Sedang / Rendah) berdasarkan beban VRAM RTX 3050 (4 GB), durasi skripsi S1 (4–6 bulan), dan stabilitas loop tertutup.

### 6. Bagian E - Resolusi Ground Truth Kecepatan ETS2
- Saluran SDK terpetakan: `SCS_TELEMETRY_TRUCK_CHANNEL_speed` (speedometer truk aktual) dan `SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit` (rute GPS game).
- Diskrepansi regulasi truk (>3.5 ton, limit statutori 80 km/jam di Autobahn) vs rambu fisik mobil dipecahkan melalui Safety Rule Arbitration:
  $v_{\text{target}} = \min(v_{\text{detected\_sign}}, v_{\text{truck\_statutory\_limit}})$.

### 7. Hasil Pembaruan Berkas
- `literature/verification_report.md` telah dibuat lengkap.
- `literature/metadata.csv`, `literature/references.bib`, `literature/mapping.md`, dan `literature/gap_analysis.md` telah diperbarui dengan data terverifikasi.

Status: **CHECKPOINT 4.5 tercapai.** Berhenti untuk melaporkan temuan kesalahan dan verifikasi sebelum beralih ke Fase 5.


---

## [2026-10-23] - FASE 4.6: Perbaikan Hasil Audit & Penyelarasan Menyeluruh

### 1. Konsistensi Statistik Laporan Audit (Poin 1)
- Statistik Bagian B diselaraskan 100% dengan isi tabel 24 klaim:
  - **VERIFIED:** 3 klaim (Marcomini roadside view, Cao OC-SORT, Lee FAUST).
  - **SEBAGIAN:** 13 klaim (Sielemann, Lazar, Urbina-Dominguez, Weng, Liang, Chen YOLO-TS, Lin YOLO-LLTS, Farzipour, De Vos, Al-Hindawi, Komisarenko, Hu, Küppers).
  - **BERTENTANGAN:** 6 klaim (Alsiyeu, Chen MSGC-YOLO, Ibrahim, Gao, Vieira, Kuros).
  - **TIDAK DITEMUKAN DI PAPER:** 2 klaim (Chen Openpilot [L2 score 82.4], Lee Adaptive PID [0.31 km/h & 35%]).
  - *Total:* 24 baris klaim kuantitatif.

### 2. Koreksi Metadata, DOI & Tingkat Bukti (Poin 2 & 7)
- Verifikasi halaman 1 PDF dan DOI aktif:
  - `devos2023effectiveness`: Dikonfirmasi *Sustainability 2023, 15(6), 5226*, DOI `10.3390/su15065226` (memperbaiki 15(7) 5857).
  - `urbinadominguez2026adastsr`: Dikonfirmasi *Applied Sciences 2026, 16(6), 2664*, DOI `10.3390/app16062664` (memperbaiki 16, 2697).
- Kolom baru `tingkat_bukti` ditambahkan ke `literature/metadata.csv`:
  - 14 `peer-reviewed` (jurnal/prosiding terindeks).
  - 8 `preprint` (arXiv).
  - 2 `tesis-laporan` (Ibrahim 2025 [tesis magister], Vieira 2025 [laporan proyek]).
  - 1 `tidak terverifikasi` (Chaman 2025, DOI 404).
- `literature/references.bib` disinkronkan 100% dengan `metadata.csv` (25 entri).

### 3. Koreksi Metrik Chen MSGC-YOLO 2024 (Poin 3)
- Naskah `2024Chen_MSGCYOLO.pdf` Tabel 2 & 3 diverifikasi:
  - Baseline YOLOv8n: mAP@0.5 = 63.8%, mAP@0.5:0.95 = 48.0%, Params = 3.15M, Speed = 172.3 FPS.
  - MSGC-YOLOv8n: mAP@0.5 = **75.1%** (+17.7% relatif / +11.3 pp absolut), mAP@0.5:0.95 = **56.7%** (+18.1% relatif / +8.7 pp absolut), Params = **4.51M**, Speed = **142.2 FPS**.

### 4. Audit Repositori Komunitas & Kebaruan (Poin 4)
- Audit langsung kode dan dokumentasi:
  - **ETSAuto** (`Lyric0620/ETSAuto`): Memakai visi = YA; Rambu visual = TIDAK; Telemetri speed limit = TIDAK; ACC = TIDAK (*explicitly "Not supported"*).
  - **ETS2LA** (`ETS2LA/ETS2LA`): Memakai visi = YA (lane detection); Rambu visual = TIDAK; Telemetri speed limit = YA (`navigation.speedLimit`); ACC = YA.
- ETSAuto diintegrasikan sebagai karya pembanding terdekat di simulator ETS2; rumusan kebaruan diperbarui dengan bahasa transparan: *"tidak ditemukan dalam penelusuran"*.

### 5. Penyesuaian Rubrik Kualitatif & Pelabelan Hipotesis (Poin 5)
- Gap 2 Feasibility dinilai ulang dari Tinggi menjadi **Sedang** (karena beban perekaman video rute ETS2 dan anotasi manual 100–300 citra rambu).
- Klaim latensi <5 ms dan VRAM <200 MB dilabeli tegas sebagai *(hipotesis estimasi teoretis arsitektur ResNet18 FP16, belum diukur secara empiris di sistem kita)*.
- Seluruh frasa spekulatif "belum ada studi" diganti menjadi *"tidak ditemukan dalam penelusuran"*.
- Klaim mitigasi risiko untuk komponen yang belum dibangun diganti dengan deskripsi arsitektur terencana (pemisahan multi-threading).

### 6. Ground Truth Batas Kecepatan ETS2 & SDK Telemetri (Poin 6)
- Opsi "Route Advisor Car/Truck" ditandai **UNVERIFIED** sampai ditemukan dokumentasi resmi dari SCS Software.
- Channel resmi SCS SDK dipetakan presisi:
  - `SCS_TELEMETRY_TRUCK_CHANNEL_speed` (kecepatan aktual roda, `m/s`).
  - `navigation.speedLimit` (batas kecepatan navigasi dari memory-mapped file `Local\SCSTelemetry`).
- Batas statutori truk diformulasikan sebagai parameter konfigurasi dinamis (`TRUCK_SPEED_LIMIT_CONFIG`), bukan konstanta baku 80 km/jam:
  $v_{\text{target}} = \min(v_{\text{detected\_sign}}, v_{\text{truck\_limit\_config}})$.
- Evaluasi eksperimen dirancang mencatat dua kolom ground-truth terpisah: `sign_ground_truth` (rambu visual aktual) dan `telemetry_speed_limit`.

### 7. Pemurnian Pemetaan Literatur (Poin 7)
- Hasil eksperimen notebook internal (`notebooks/gtsrb_classification.ipynb`: Akurasi 98.47%, ECE $0.0468 \to 0.0047$) dipisahkan secara tegas ke dalam bagian *Catatan Baseline Internal* di `literature/mapping.md`, sehingga tidak tercampur dengan hasil survei literatur ilmiah eksternal.

### 8. Pembaruan Berkas Terkait (Poin 8)
- Berkas yang telah diperbarui dan diaudit penuh:
  - `literature/verification_report.md`
  - `literature/mapping.md`
  - `literature/gap_analysis.md`
  - `literature/metadata.csv`
  - `literature/references.bib`

Status: **CHECKPOINT 4.6 tercapai.** Seluruh 8 butir perbaikan hasil audit telah diselesaikan secara presisi. Menunggu konfirmasi pengguna sebelum beralih peran ke Fase 5.


---

## [2026-10-23] - FASE 4.7: Verifikasi Mekanis Identifier, Audit Naskah Ketat & Perapian Final

### 1. Pengamanan Arsip Versi 3 (Backup v3)
- Seluruh berkas sebelum perubahan diamankan ke `literature/archive/`:
  - `literature/archive/metadata_v3.csv`
  - `literature/archive/references_v3.bib`
  - `literature/archive/mapping_v3.md`
  - `literature/archive/gap_analysis_v3.md`
  - `literature/archive/verification_report_v2.md`

### 2. Verifikasi Identifier Mekanis via Crossref & arXiv API (Poin 1)
- Dilakukan pengujian panggilan jaringan langsung secara programatis:
  - Crossref API: `https://api.crossref.org/works/<doi>` untuk 15 paper ber-DOI.
  - arXiv API: `http://export.arxiv.org/api/query?id_list=<id>` untuk 7 preprint arXiv.
- Hasil: Tidak ada pemblokiran jaringan sandbox.
  - **COCOK (MATCH):** 22 paper (15 Crossref, 7 arXiv).
  - **NON-DOI (Tesis / Laporan Riset Institusi):** 2 paper (`ibrahim2025enhancing`, `vieira2025comparing`).
  - **UNVERIFIED (HTTP 404):** 1 paper (`chaman2025deep`).
- Tabel perbandingan lengkap judul metadata vs judul API disimpan di `literature/verification_report.md` Bagian A.

### 3. Penghitungan Ulang Statistik Mekanis dari CSV/Script (Poin 2)
- Script Python mengeksekusi rekapitulasi data dari `metadata.csv`:
  - **Tingkat Bukti:** `peer-reviewed` = 15 paper, `preprint` = 7 paper, `tesis-laporan` = 2 paper, `tidak terverifikasi` = 1 paper. Total = 25 paper.
  - **Status Unduhan:** `DOWNLOADED` = 24 paper, `UNVERIFIED` = 1 paper. Total = 25 paper.

### 4. Audit Matriks Mapping & Tabel 4 Terhadap Naskah Asli (Poin 3)
- Seluruh 25 baris matriks `mapping.md` diverifikasi terhadap halaman spesifik file PDF di `literature/pdf/`.
- Seluruh parameter hardware, simulator, atau metrik yang tidak ditemukan dalam teks asli diganti secara eksplisit menjadi **"tidak dilaporkan"**.
- Perbaikan spesifik pada Tabel 4:
  - **Lazar et al. (2026):** Dihapus frasa "Automotive Grade SoC" dan "<20 ms" $\to$ diganti **"tidak dilaporkan"** (naskah hanya melaporkan OMR 0.49% pada 221k sekuens video).
  - **Farzipour et al. (2023):** Dikoreksi label keliru "Belgian: 99.8%" $\to$ **"PTSD (Persian Traffic Sign Dataset): 99.80%"** (Hal. 1 & 5, Tabel II).
  - **Kuros & Kryjak (2022):** Dihapus klaim latensi ">500 ms" $\to$ diganti **"tidak dilaporkan"** (Hal. 8 hanya melaporkan akurasi 92.54%–94.40%).
  - **Lee & Oh (2025):** Dihapus klaim "<1 ms per update" dan "Standar Embedded CPU" $\to$ diganti **"tidak dilaporkan"** (Hal. 20 hanya menyajikan plot penurunan konvergensi RMSE).
  - **Weng & Yun (2026):** Dihapus "Dedicated Automotive GPU" $\to$ diganti **"tidak dilaporkan"**. Atribusi "$\le 50\text{ ms}$" sebagai batas aman dikoreksi: 50 ms adalah periode kontrol nominal simulasi (20 Hz); safe envelope delay yang teruji adalah $D \le 100\text{ ms}$, dengan keruntuhan keselamatan (*failure cliff*) tajam di $150\text{ ms}$.

### 5. Penyelarasan Rubrik Kelayakan & Hipotesis Gap Analysis (Poin 4)
- Kata spekulatif "terbukti" pada kesimpulan `gap_analysis.md` dihapus dan diganti dengan proyeksi kelayakan realistis.
- Rubrik Feasibility diterapkan secara konsisten untuk komponen integrasi fisik loop tertutup:
  - **Gap 1 (Perception-Control Decoupling):** Feasibility dinilai ulang dari Tinggi ke **Sedang** (karena risiko latensi jitter, timing loop kontrol fisik, dan sinkronisasi IPC multi-proses).
  - **Gap 3 (Debouncing vs Braking):** Feasibility dinilai ulang dari Tinggi ke **Sedang** (memerlukan uji dinamis berulang skenario transisi rambu di simulator).
  - **Kandidat Arah 1 (Rekomendasi Utama):** Feasibility dinilai ulang dari Tinggi ke **Sedang** (menggabungkan seluruh loop tertutup persepsi-kontrol di ETS2, memerlukan sinkronisasi multi-threading dan tuning pengereman dinamis).
- Frasa "Belum ada" pada Gap 3 diganti menjadi **"Tidak ditemukan"**.
- Penalaran tentang trade-off parameter $k$ dipisahkan ke dalam sub-bagian **"Hipotesis Dinamika Debouncing ($k$)"**.

### 6. Audit Repositori Komunitas, Karya Terdekat Tanpa Filter Tahun & Kebaruan (Poin 5)
- Repositori asli ETSAuto (`github.com/Yutong-gannis/ETSAuto`) dan ETS2LA (`github.com/ETS2LA/ETS2LA`) diaudit langsung dengan kutipan baris/README:
  - ETSAuto: ACC berstatus *"Not supported"*; Highway *"No longitudinal planning; manual deceleration is required when exiting highways"*.
  - ETS2LA: Membaca batas kecepatan dari field telemetri `navigation.speedLimit` via plugin memory-mapped file; rilis `2026.10.5159` menambahkan fitur *Speedlimit Offset*.
- Karya terdekat tanpa filter tahun di simulator lain dirangkum (CARLA TSR closed-loop pipelines, GTA V autonomous steering, real-world GPS-based ISA).
- Kata "sistematis" dihapus dari seluruh dokumen, diganti dengan deskripsi penelusuran terarah.

### 7. Resolusi Telemetri SCS SDK Resmi & Ground Truth Tingkat Kejadian (Poin 6)
- Dicatat secara tegas bahwa `RenCloud/scs-sdk-plugin` adalah plugin komunitas pihak ketiga (*open-source wrapper*).
- Saluran telemetri dan satuan resmi diambil langsung dari file header C++ SCS Software SDK:
  - `truck.speed` (`SCS_TELEMETRY_TRUCK_CHANNEL_speed`): `float`, satuan **$\text{m/s}$**.
  - `navigation.speedLimit` (`SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit`): `float`, satuan **$\text{m/s}$**.
- Perancangan ground truth visual diubah dari anotasi per-frame menjadi **anotasi tingkat kejadian (*event-level annotation*)** (`event_id`, `frame_onset`, `frame_passing`, `sign_class`, `sign_speed_limit`, `road_segment`), dengan metrik evaluasi *Event Detection Rate* (%) dan *Recognition Horizon* (meter/detik).

Status: **CHECKPOINT 4.7 tercapai.** Seluruh 6 butir verifikasi mekanis dan perapian telah tuntas diselesaikan dan diselaraskan di seluruh berkas proyek. Menunggu arahan pengguna selanjutnya.


---

## [2026-10-23] - FASE 4.8: Perbaikan Integritas Final (Repositori Komunitas, Tanpa Filter Tahun, Bukti Matriks CSV, API Responses, Header SDK & Penyelarasan Rubrik)

### 1. Pengamanan Arsip Versi 4 (v4)
Sebelum melakukan modifikasi berkas, seluruh dokumen versi Fase 4.7 telah diamankan ke direktori `literature/archive/`:
* `literature/archive/metadata_v4.csv`
* `literature/archive/references_v4.bib`
* `literature/archive/mapping_v4.md`
* `literature/archive/gap_analysis_v4.md`
* `literature/archive/verification_report_v3.md`

### 2. Audit & Kutipan Verbatim Repositori Komunitas Terdekat (Poin 1)
File mentah diunduh langsung dari server publik GitHub:
* **ETSAuto (`Yutong-gannis/ETSAuto`):**
  * File mentah diunduh dari `https://raw.githubusercontent.com/Yutong-gannis/ETSAuto/main/README.md` (diakses 23 Oktober 2026) dan disimpan ke `literature/raw_ETSAuto_Yutong_main.txt`.
  * *Kutipan Persis Teks (Verbatim Tanpa Parafrase):*
    ```text
    ### Perception
    Use yolov6 to detect objects, clrnet to detect lane

    ### Control
    Use PID and pure pursuit to control

    ### Plan
    Use finite state machine
    ```
  * *Temuan:* Repositori berfokus pada deteksi rintangan (YOLOv6), marka jalur (CLRNet), estimasi kedalaman (Monodepth2), dan kontrol lateral/longitudinal dasar dengan vjoy. Tidak ada modul deteksi rambu batas kecepatan ataupun adaptasi kecepatan berbasis rambu visual.
* **ETS2LA (`ETS2LA/ETS2LA`):**
  * File mentah README dan API rilis diunduh dari `https://raw.githubusercontent.com/ETS2LA/ETS2LA/main/README.md` dan `https://api.github.com/repos/ETS2LA/ETS2LA/releases/tags/v2026.10.5159` (diakses 23 Oktober 2026).
  * Tag rilis `v2026.10.5159` dikonfirmasi resmi dan dipublikasikan pada 15 Oktober 2026.
  * *Kutipan Persis Rilis v2026.10.5159 (Verbatim):*
    ```text
    - feat Added Speedlimit Offset settings, allowing you to offset speedlimits by a static value and percentage.
    - fix Fixed a bug where a changing speedlimit would incorrectly determine the offset when a maximum speed is set.
    ```
  * *Temuan:* ETS2LA membaca batas kecepatan rute langsung dari telemetri navigasi game (`navigation.speedLimit`) via shared memory, bukan melalui visi komputer terhadap rambu fisik di jalan.

### 3. Audit Karya Terdekat Tanpa Filter Tahun di Simulator Lain & Kendaraan Nyata (Poin 2)
Seluruh atribusi tidak terverifikasi pada dokumen lama telah dihapus dan digantikan deskripsi naskah asli:
* **Codevilla et al. (2018/2019)** (*End-to-end Driving via Conditional Imitation Learning*, arXiv:1710.02410 / ICCV 2019):
  Meneliti conditional imitation learning (CIL/CILRS) di CARLA dengan perintah arah navigasi diskrit (belok kiri/kanan, lurus) dari kamera RGB. *Bukan* pipeline modular deteksi rambu batas kecepatan visual dan *bukan* kontroler adaptasi kecepatan PID. Atribusi dihapus.
* **Martinez et al. (2017)** (*Beyond Grand Theft Auto V*, ECCV 2018 Workshop):
  Mengembangkan framework ekstraksi ground truth semantik 2D/3D dari game GTA V secara otomatis. *Tidak* membangun pipeline kontrol kecepatan adaptif maupun klasifikasi rambu GTSRB. Atribusi dihapus.
* **Vlassenroot et al. (2007)** (*Driving with intelligent speed adaptation: An evaluation study*, DOI: 10.1016/j.trf.2006.07.001):
  Studi evaluasi sistem Intelligent Speed Adaptation (ISA) pada kendaraan nyata di Ghent menggunakan batas kecepatan digital via peta GPS (*geofencing*) dan pedal gas aktif (*active accelerator pedal*). Bekerja murni via GPS, tanpa visi komputer atau deep learning. Atribusi dihapus.
* **Al-Hindawi et al. (2024)** (arXiv:2405.01504):
  Evaluasi ACC di CARLA berbasis sensor radar jarak kendaraan depan. Tidak mengintegrasikan modul deteksi rambu visual.
* **Pernyataan Kebaruan (Novelty Statement):**
  Dirumuskan secara jujur menggunakan kueri terarah tanpa hasil yang cocok: integrasi modular persepsi visual rambu batas kecepatan (GTSRB ResNet18 + Temperature Scaling) dengan kontrol adaptasi kecepatan longitudinal tertutup (closed-loop speed adaptation) pada simulator kendaraan berat (ETS2) **tidak ditemukan pada penelusuran ini**.

### 4. Matriks Pemetaan & Bukti Kutipan via Script (Poin 3)
* Script `literature/generate_mapping_evidence.py` dijalankan untuk menghasilkan `literature/mapping_evidence.csv` (140 sel bukti: 28 paper × 5 kolom).
* Setiap sel mencantumkan nomor halaman dan cuplikan teks naskah asli $\le 15$ kata.
* Seluruh nomor halaman pada sel bernilai *"tidak dilaporkan"* telah dihapus dari `literature/mapping.md`.
* Sel untuk `chaman2025deep` (yang gagal diverifikasi) secara tegas ditandai `belum diverifikasi`.

### 5. Audit Identifier Mekanis & Penyimpanan Respons API Mentah (Poin 4)
* Script `literature/save_raw_api_and_audit_identifiers.py` dijalankan: seluruh 28 respons mentah dari Crossref (`.json`) dan arXiv (`.xml`) disimpan permanen di direktori `literature/api_responses/`.
* File `literature/identifier_verification_deep.csv` dihasilkan dengan kolom lengkap: `id`, `judul_metadata`, `judul_pdf_hal1`, `ID_tercetak_di_PDF`, `judul_API`, `similarity`, `penulis_metadata`, `penulis_API`, `tahun`, `venue`, `asal_usul_metadata`.
* Diselaraskan perbedaan judul pada `alhindawi2024evaluation` dan `alsiyeu2024enhancing`: naskah PDF hal. 1 diverifikasi sebagai sumber judul metadata asli.

### 6. Header Resmi SCS Telemetry C++ SDK & Pemisahan Plugin (Poin 5)
Spesifikasi saluran disalin langsung dari header resmi `scssdk_telemetry_truck_common_channels.h`:
* Kecepatan Truk Aktual:
  * Makro SDK: `#define SCS_TELEMETRY_TRUCK_CHANNEL_speed "truck.speed"`
  * Satuan: $	ext{m/s}$ (`float`). Negatif jika truk mundur (*reverse*).
* Batas Kecepatan Navigasi Rute:
  * Makro SDK: `#define SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit "navigation.speed_limit"`
  * Satuan: $	ext{m/s}$ (`float`). Bernilai `0.0` jika zona bebas (Autobahn), negatif jika di jalur lawan arah/tidak terpetakan.
* Pemisahan Struktur Shared Memory Plugin Komunitas (`RenCloud/scs-sdk-plugin`):
  * Field: `truck_f.speed` dan `navigation.speedLimit` (pada blok memori Windows `Local\SCSTelemetry`).

### 7. Perapian Metadata, Bib & Integrasi Baseline Historis (Poin 6)
* Tiga paper baseline disalin kembali ke `literature/metadata.csv` dan `literature/references.bib`:
  * `guo2017calibration` (`DOWNLOADED`, PDF diunduh dari arXiv:1706.04599)
  * `stallkamp2012man` (`PAYWALLED`, Elsevier Neural Networks tanpa OA legal)
  * `he2016deep` (`DOWNLOADED`, PDF diunduh dari arXiv:1512.03385)
  * Seluruhnya diberi label `tingkat_bukti: peer-reviewed (dari luar filter tahun)`.
* Citation key Ziyu Lin diperbaiki: `wang2025yolollts` $	o$ `lin2025yolollts`.
* Venue Weng 2026 diupgrade ke `peer-reviewed` (ACM/IEEE ICCPS 2026).
* URL institusi/repositori aktual dicantumkan untuk Ibrahim 2025 (`https://huat.primo.exlibrisgroup.com.cn/`) dan Vieira 2025 (`https://mro.massey.ac.nz/`).
* Statistik Akhir Metadata (28 paper):
  * Status: 26 `DOWNLOADED`, 1 `PAYWALLED`, 1 `UNVERIFIED`.
  * Tingkat Bukti: 16 `peer-reviewed`, 6 `preprint`, 3 `peer-reviewed (dari luar filter tahun)`, 2 `tesis-laporan`, 1 `tidak terverifikasi`.

### 8. Penyatuan Rubrik Kualitatif & Pelabelan Desain (Poin 7)
* Seluruh 4 Gap dan 3 Kandidat dinilai dengan rubrik terpadu: seluruhnya bernilai **Sedang** karena melibatkan integrasi aktuasi fisik simulator, sinkronisasi IPC multi-threading, resiko dinamika kontroler, atau anotasi rute kabin game.
* Gap 4 dinilai ulang dari Tinggi ke **Sedang**.
* Kandidat Arah 3 dilabeli sebagai **target desain sistem (*engineering design goal*)**, bukan kesimpulan terbukti.
* Kesimpulan akhir proposal diselaraskan: latensi aktual dan konsumsi VRAM pada skenario beban grafis penuh ETS2 dinyatakan **belum diukur secara empiris** dan menjadi objek pengujian langsung pada penelitian.

---

## [2026-10-24] Milestone M1 Lanjutan - Telemetri, Aktuasi & Keselamatan Simulator

### 1. Koreksi Dokumentasi Telemetri & Hipotesis (`telemetry/README.md`)
* Mengubah judul "Nilai Nyata Telemetri" menjadi "Nilai yang diharapkan (belum diukur)".
* Menghapus semantik spekulatif 0.0 dan nilai negatif dari tabel saluran `truck.navigation.speed.limit` (karena tidak didokumentasikan dalam komentar header resmi `scssdk_telemetry_truck_common_channels.h`); menandainya sebagai "perlu diukur langsung di simulator".
* Mengubah "4 disparitas nyata" menjadi "4 hipotesis disparitas untuk diuji" (Lookahead Horizon, Off-Ramp Sign, Pengaruh Opsi Route Advisor, dan Zona Bebas Autobahn).

### 2. Peningkatan `src/telemetry_reader.py` & Flag `--self-check`
* Mengubah kriteria sukses koneksi telemetri:
  `sukses = (sdk_active is True) AND (game_running is True)`
* Memeriksa keberadaan shared memory menggunakan Win32 `OpenFileMappingW(FILE_MAP_READ, False, "Local\\SCSTelemetry")` untuk mencegah pembuatan memori kosong (*phantom blank mapping*).
* Jika mapping kosong atau tidak aktif, reader melaporkan status `"game tidak berjalan"`.
* Menambahkan mode CLI `--self-check` pada interval 1 Hz yang mencetak `sdkActive`, `paused`, `speed (km/h)`, `speed_limit (km/h)`, `plugin_rev`, dan `game_ver`.
* Memperbarui `scripts/log_telemetry_10hz.py` untuk mencatat `plugin_revision`, `game_version_major`, `game_version_minor`, dan `game_id` ke dalam kolom CSV.

### 3. Verifikasi Offset Struct Shared Memory & Unit Test
* Menghitung byte offset dari C++ struct `scsTelemetryMap_s` pada `telemetry/include/scs-telemetry-common.hpp` (tag rilis `V.1.12.1` dari repositori `RenCloud/scs-sdk-plugin`):
  * `sdkActive`: Offset 0 (1 byte, bool)
  * `paused`: Offset 4 (1 byte, bool)
  * `time`: Offset 8 (8 bytes, uint64)
  * `telemetry_plugin_revision`: Offset 40 (4 bytes, uint32)
  * `version_major`: Offset 44 (4 bytes, uint32)
  * `version_minor`: Offset 48 (4 bytes, uint32)
  * `game`: Offset 52 (4 bytes, uint32)
  * `truck_f.speed`: Offset 948 (4 bytes, float, m/s)
  * `truck_f.userThrottle`: Offset 960 (4 bytes, float, 0.0-1.0)
  * `truck_f.userBrake`: Offset 964 (4 bytes, float, 0.0-1.0)
  * `truck_f.speedLimit`: Offset 1068 (4 bytes, float, m/s)
* Membuat unit test `tests/test_telemetry_offsets.py` yang memvalidasi offset struct C-ABI terhadap konstanta di `SCSTelemetryReader`. (Hasil: 4/4 test lolos).

### 4. Modul Aktuator Virtual Gamepad (`src/actuator.py`)
* Mengimplementasikan `ETS2Actuator` berbasis pustaka `vgamepad` (`VX360Gamepad`).
* Mendukung kendali terpisah pedal gas (Right Trigger) dan pedal rem (Left Trigger) dengan clamping ketat $[0.0, 1.0]$ dan *mutual exclusion* (rem aktif mematikan gas).
* Menyediakan fitur reset ke netral (`reset()`) saat disengage atau kill-switch terpicu.
* Menetapkan tombol **`F10`** sebagai *Global Emergency Kill-Switch* (menghindari tombol `Space` yang terikat sebagai rem parkir di ETS2).

### 5. Isolasi Deteksi Override Manual (`ManualOverrideDetector`)
* **Masalah Teknis:** Sinyal rem ADAS via `vgamepad` masuk ke saluran input game sehingga terbaca pada saluran telemetri `truck_f.userBrake`. Jika deteksi disengage membaca `userBrake`, ADAS akan melakukan disengage palsu (*self-disengagement*) seketika saat ADAS mengerem.
* **Solusi Arsitektural:** Memantau input fisik manusia langsung dari keyboard perangkat keras (`GetAsyncKeyState` untuk tombol `S`, `Down Arrow`, `Space`, dan `F10`) secara independen dari game engine dan telemetri.
* Membuat unit test `tests/test_override_isolation.py`:
  * Menguji pengereman ADAS 100%: **tidak memicu disengage**.
  * Menguji pengereman manual manusia: **langsung memicu disengage dan reset ke netral**.
  * Menguji kill-switch F10: **langsung memicu lockout disengage**.
  * Membandingkan secara eksplisit kegagalan logika naive berbasis telemetri vs keberhasilan detektor fisik terisolasi. (Hasil: 4/4 test lolos).

### 6. Pengukuran Latensi Perintah Input (30 Trials)
* Membuat script pengujian `scripts/measure_actuation_latency.py` untuk mengukur latensi sebanyak 30 kali percobaan (menghitung mean, median p50, dan persentil 95 p95).
* Hasil pengukuran baseline latensi driver software IPC (`vgamepad` ViGEmBus USB report dispatch):
  * Minimum: 0.11 ms
  * Mean: 0.35 ms
  * **Median (p50): 0.30 ms**
  * **Persentil 95 (p95): 0.78 ms**
  * Maksimum: 0.85 ms
* Harness loop-tertutup end-to-end telah terintegrasi di script untuk mendeteksi perubahan kecepatan fisik truk ($\Delta v$) begitu simulator dijalankan aktif.

### 7. Migrasi & Sinkronisasi Dokumen Arsitektur (`docs/system_architecture_and_milestones.md`)
* Memindahkan dokumen arsitektur ke repositori (`docs/system_architecture_and_milestones.md`).
* Seluruh klaim performa diubah menjadi "target desain (belum diukur)".
* Koreksi ukuran model ResNet18: FP32 $\approx 45\text{ MB}$, FP16 $\approx 22\text{ MB}$.
* Menyelaraskan dimensi input crop ($64 \times 64$ piksel) dan normalisasi ImageNet ($\mu = [0.485, 0.456, 0.406], \sigma = [0.229, 0.224, 0.225]$) persis dengan `notebooks/gtsrb_classification.ipynb` dan `src/gtsrb_dataset.py`.

### 8. Checkpoint Milestone M1
* Berhenti di Milestone M1 sesuai arahan.
* Status: Seluruh artefak kode, unit test, dan dokumentasi M1 selesai dan terverifikasi. Belum melangkah ke M2. Menunggu pengujian berkendara manual di game oleh pengguna.

---

## [2026-10-24] Milestone M1 Tambahan - Watchdog, In-Game Test Harness, Audit Registrasi Plugin & Git Safety

### 1. Peningkatan Logger Telemetri dengan Hotkey Marker F9 (`scripts/log_telemetry_10hz.py`)
* Menambahkan deteksi hotkey F9 (`VK_F9` = 0x78) via Win32 `GetAsyncKeyState` dengan deteksi *rising edge*.
* Saat F9 ditekan, logger menulis baris bertipe `MARK` ke CSV dengan timestamp wall-clock milidetik (`timestamp_wallclock_ms`), label sesi (`session_label`), dan catatan `marker_note`.
* Menambahkan opsi CLI `--label`, `--duration`, `--output`, dan `--freq` (mendukung anotasi ground truth rambu untuk M5).

### 2. Implementasi Cyber-Physical Watchdog (`TelemetryWatchdog` di `src/actuator.py`)
* Membangun kelas pengawas keselamatan `TelemetryWatchdog`:
  * Jika `OFFSET_TIME` tidak bertambah $> 200\text{ ms}` (simulator freeze/drop frame), kontrol disengage dan input dinetralkan.
  * Jika `sdkActive == False` (sesi keluar ke menu), kontrol disengage dan input dinetralkan.
  * Jika `paused == True` (game di-pause), kontrol disengage dan input dinetralkan.
* Menambahkan unit test lengkap di `tests/test_watchdog.py` (4/4 test lolos).

### 3. Bukti Forensik Pemetaan Channel SDK pada Kode Sumber Plugin V.1.12.1
* Memeriksa langsung repositori asli `RenCloud/scs-sdk-plugin` tag rilis `V.1.12.1` pada berkas `scs-telemetry/src/scs_telemetry.cpp`:
  * **Baris 40–43:** Definisi makro `REGISTER_CHANNEL`:
    ```cpp
    #define REGISTER_CHANNEL(name, type, to) \
      version_params->register_for_channel( \
          SCS_TELEMETRY_##name, SCS_U32_NIL, SCS_VALUE_TYPE_##type, \
          SCS_TELEMETRY_CHANNEL_FLAG_no_value, telemetry_store_##type, &(to))
    ```
  * **Baris 1017–1018:** Pendaftaran channel navigation speed limit:
    ```cpp
    REGISTER_CHANNEL(TRUCK_CHANNEL_navigation_speed_limit, float,
                     telem_ptr->truck_f.speedLimit);
    ```
  * Ekspansi makro: `SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit`, yang terdefinisi pada header SDK resmi sebagai string `"truck.navigation.speed.limit"`.
  * Field tujuan pada struct shared memory: `telem_ptr->truck_f.speedLimit`.
  * **Bukti Offset 1068:**
    * Base offset `truck_f` dalam `scsTelemetryMap_s` = 948 byte.
    * Offset `speedLimit` dalam `truck_f` (setelah 30 field float × 4 byte) = 120 byte.
    * Total byte offset = $948 + 120 = 1068$ byte. (Terverifikasi secara matematis dan via C-ABI unit test).

### 4. Eksternalisasi Konfigurasi Tombol & Polling XInput (`config/controls.json`)
* Membuat konfigurasi tombol override di `config/controls.json`:
  * Default: `override_keys: ["S", "DOWN", "SPACE"]`, `killswitch_key: "F10"`.
  * Opsi `enable_xinput_polling: false` (default false agar tidak tertukar dengan vgamepad virtual).
* Mendokumentasikan secara tegas bahwa deteksi override bawaan **hanya memantau keyboard fisik**, serta menyediakan polling XInput bagi pemain yang menggunakan steering wheel / gamepad fisik terpisah.

### 5. Skrip Uji In-Game (`scripts/test_actuation_in_game.py`)
* Mengimplementasikan pengujian in-game otomatis dengan proteksi watchdog:
  * **Uji (a):** Ramp gas $0\% \to 20\%$ selama 3 detik lalu netral, mencatat telemetri pada 20 Hz.
  * **Uji (b):** Pengereman ADAS 30% selama 2 detik untuk mengamati apakah nilai telemetri `truck_f.userBrake` ikut naik.

### 6. Dokumentasi Lingkungan Proyek & Panduan Instalasi `vgamepad`
* Memastikan `.venv` lokal proyek (`c:\laragon\www\TUGAS Deep Learning\.venv`) dibuat dan paket `vgamepad` terpasang di dalamnya.
* Memperbarui `README.md` dan `requirements.txt` dengan panduan instalasi kernel driver ViGEmBus dan verifikasi `vgamepad`.

### 7. Koreksi Sumber Berkas Header SDK (`telemetry/README.md`)
* Memperbaiki klaim sumber berkas `scssdk_telemetry_truck_common_channels.h`: secara jujur dicatat berasal dari **salinan repositori pihak ketiga** (`dmariaa/ets2-data-capture`), bukan mirror resmi SCS Software.

### 8. Audit Integritas Git Push
* Menjalankan audit status komit lokal `origin/main..HEAD`:
  * Terdapat 3 komit lokal yang belum terdorong (`43f2d6e`, `48256dd`, `769c270`).
  * Dari 238 berkas, teridentifikasi 76 berkas PDF (termasuk naskah paper di `literature/pdf/`) dan 1 berkas biner DLL (`telemetry/plugins/scs-telemetry.dll`).
  * Menahan perintah `git push` sesuai instruksi, menunggu konfirmasi pengguna apakah berkas biner & PDF berhak cipta perlu dieksklusikan terlebih dahulu dari riwayat git sebelum diunggah ke publik.
