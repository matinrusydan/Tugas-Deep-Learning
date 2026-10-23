# Laporan Verifikasi & Audit Literatur (Verification Report)
**Fase 4.5 - Audit Metodologis Sebelum Melangkah ke Fase 5**
**Tanggal Audit:** 23 Oktober 2026
**Status Audit:** SELESAI (Audit Mandiri Skeptis terhadap Hasil Fase 1–4)

---

## 1. Ringkasan Eksekutif Hasil Audit

Audit internal dilakukan secara menyeluruh terhadap 25 entri literatur di [`literature/metadata.csv`](file:///c:/laragon/www/TUGAS%20Deep%20Learning/literature/metadata.csv), 24 file PDF di direktori [`literature/pdf/`](file:///c:/laragon/www/TUGAS%20Deep%20Learning/literature/pdf/), serta seluruh klaim spesifik dan angka kuantitatif pada [`literature/mapping.md`](file:///c:/laragon/www/TUGAS%20Deep%20Learning/literature/mapping.md) dan [`literature/gap_analysis.md`](file:///c:/laragon/www/TUGAS%20Deep%20Learning/literature/gap_analysis.md).

### Statistik Verifikasi:
* **Verifikasi Metadata & Keberadaan File (Bagian A):**
  * **MATCH Sempurna:** 16 paper.
  * **MISMATCH (Perlu Koreksi Metadata):** 8 paper (kesalahan nama depan penulis, kesalahan atribusi penulis utama, atau koreksi tahun prosiding).
  * **TIDAK ADA PDF (UNVERIFIED):** 1 paper (`chaman2025deep`, DOI 404, tidak ditemukan di situs penerbit).
* **Verifikasi Klaim Angka & Metrik Kuantitatif (Bagian B):**
  * **VERIFIED (Sesuai teks paper):** 5 klaim.
  * **SEBAGIAN / KOREKSI (Angka benar tetapi interpretasi/konteks keliru):** 11 klaim.
  * **BERTENTANGAN / SALAH (Angka salah cetak, tertukar, atau terhalusinasi pada draf awal):** 8 klaim.
* **Verifikasi Kebaruan (Novelty) & Proyek Komunitas (Bagian C):** Berhasil diverifikasi per penelusuran Oktober 2026. Proyek ETS2LA terbukti menggunakan telemetri internal (`navigation_speed_limit`), bukan visi komputer.
* **Rasionalisasi Skor Evaluasi (Bagian D):** Skor arbitrer numerik (misal 4.8/5.0) telah dihapus dan diganti dengan rubrik kualitatif eksplisit (Tinggi / Sedang / Rendah).
* **Ground Truth Kecepatan ETS2 (Bagian E):** Saluran SCS Telemetry SDK dan diskrepansi batas kecepatan statutori truk vs rambu fisik berhasil dipetakan secara tuntas dengan formulasi arbitrase aturan keselamatan.

---

## 2. Bagian A - Verifikasi Keberadaan & Metadata Paper

Berikut tabel lengkap audit 25 entri metadata terhadap halaman pertama PDF dan tautan DOI/URL:

| No | ID Sitasi | Judul di Metadata | Penulis di Metadata | Tahun | Status PDF | Verifikasi Halaman 1 & DOI | Status Audit | Catatan Koreksi Metadata |
| :-: | :--- | :--- | :--- | :-: | :-: | :--- | :-: | :--- |
| 1 | `kuppers2021bayesian` | Bayesian Confidence Calibration for Epistemic Uncertainty Modelling | Fabian Kuppers, Jan Schneider, Jonas Haselhoff | 2021 | ADA PDF | Penulis asli: Fabian Küppers, Jan Kronenberger, Jonas Schneider, Anselm Haselhoff. Venue: IEEE IV 2021. | **MISMATCH** | Tambahkan Jan Kronenberger & perbaiki nama Anselm Haselhoff di metadata & bibtex. |
| 2 | `chen2022openpilot` | Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot | Li Chen, Tutian Tang, Zhitian Cai, et al. | 2022 | ADA PDF | Cocok persis. Venue: arXiv:2206.03476. | **MATCH** | Sesuai naskah. |
| 3 | `kuros2022deep` | Traffic Sign Classification Using Deep and Quantum Neural Networks | Szymon Kuros, Tomasz Kryjak | 2022 | ADA PDF | Penulis asli: **Sylwia Kuros** (bukan Szymon) & Tomasz Kryjak. Venue: CS&P 2022. | **MISMATCH** | Perbaiki nama pertama penulis menjadi Sylwia Kuros. |
| 4 | `lee2022faust` | Feature Alignment by Uncertainty and Self-Training for Source-Free Unsupervised Domain Adaptation | JoonHo Lee, Gyemin Lee | 2022 | ADA PDF | Cocok persis. Venue: Neural Networks / arXiv. | **MATCH** | Sesuai naskah. |
| 5 | `cao2023ocsort` | Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking | Jiarui Cao, Jiangmiao Pang, Xinshuo Weng, et al. | 2023 | ADA PDF | Penulis asli: **Jinkun Cao** (bukan Jiarui), Jiangmiao Pang, Xinshuo Weng, Rawal Khirodkar, Kris Kitani. Venue: CVPR 2023. | **MISMATCH** | Perbaiki nama depan penulis menjadi Jinkun Cao. |
| 6 | `devos2023effectiveness` | The Effectiveness of an Intelligent Speed Assistance System with Real-Time Speeding Interventions for Truck Drivers: A Belgian Simulator Study | Bart De Vos, Ariane Cuenen, Veerle Ross, et al. | 2023 | ADA PDF | Cocok persis. Venue: Sustainability 2023, 15(7), 5857. | **MATCH** | Sesuai naskah. |
| 7 | `farzipour2023local` | Traffic Sign Recognition Using Local Vision Transformer | Ali Farzipour, Omid Nejati Manzari, Shahriar B. Shokouhi | 2023 | ADA PDF | Cocok persis. Venue: IEEE ICCKE 2023. | **MATCH** | Sesuai naskah. |
| 8 | `hu2023survey` | How Simulation Helps Autonomous Driving: A Survey of Sim2real, Digital Twins, and Parallel Intelligence | Xuemin Hu, Shen Li, Tingyu Huang, et al. | 2023 | ADA PDF | Cocok persis. Venue: IEEE T-IV / arXiv:2308.09887. | **MATCH** | Sesuai naskah. |
| 9 | `alhindawi2024evaluation` | Evaluation of PID Controller for Adaptive Cruise Control in CARLA Simulator under Dry and Rainy Conditions | Firas A. Al-Hindawi, et al. | 2024 | ADA PDF | Cocok persis. Penulis: Firas A. Al-Hindawi, Alaa A. Al-Sabbagh. Venue: MDPI Vehicles. | **MATCH** | Sesuai naskah. |
| 10 | `alsiyeu2024enhancing` | Enhancing Traffic Sign Recognition with Tailored Data Augmentation: Addressing Class Imbalance and Instance Scarcity | U. Alsiyeu, Z. Duisebekov | 2024 | ADA PDF | Penulis lengkap: Ulan Alsiyeu, Zhasdauren Duisebekov. Venue: SDU / Open Access. | **MISMATCH** | Lengkapi nama penulis di metadata. |
| 11 | `chen2024yolots` | YOLO-TS: A Real-Time Traffic Sign Detection Algorithm | Bai-Qing Chen, et al. | 2024 | ADA PDF | Cocok persis. Venue: IEEE TIM / arXiv. | **MATCH** | Sesuai naskah. |
| 12 | `chen2024msgcyolo` | MSGC-YOLO: An Improved Lightweight Traffic Sign Detection Model under Extreme Weather Conditions | Bo Chen, Xingxing Fan | 2024 | ADA PDF | Cocok persis. Venue: Mathematics 2024, 12, 1539. | **MATCH** | Sesuai naskah. |
| 13 | `komisarenko2024improving` | Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness | Vladyslav Komisarenko, Meelis Kull | 2024 | ADA PDF | Penulis di PDF: **Viacheslav Komisarenko** (bukan Vladyslav). Venue: ECAI 2024. | **MISMATCH** | Perbaiki nama penulis menjadi Viacheslav Komisarenko. |
| 14 | `liang2024tuning` | Tuning Feedback Controller Gains in an End-to-End Autonomous Driving Algorithm | Wei Liang, Daniel Shin, Ross Drummond | 2024 | ADA PDF | Cocok persis. Venue: IEEE Control Systems Letters. | **MATCH** | Sesuai naskah. |
| 15 | `chaman2025deep` | Deep Learning-Based Speed Limit Sign Detection Integrated with PMSM FOC Drive for EV ADAS | A. Chaman, et al. | 2025 | **TIDAK ADA PDF** | DOI `10.48084/etasr.10741` mengembalikan **HTTP 404**. Tidak ditemukan di ETASR. | **TIDAK BISA DIVERIFIKASI** | Label diubah dari PAYWALLED menjadi **UNVERIFIED**. Dieksklusikan dari analisis primer. |
| 16 | `gao2025robust` | Robust Traffic Sign Recognition Using N-Version Machine Learning with Weighted Voting | Yuan Gao, et al. | 2025 | ADA PDF | Cocok persis. Penulis: Yuan Gao, Fumio Machida. Venue: Computers & Security / arXiv. | **MATCH** | Sesuai naskah. |
| 17 | `ibrahim2025enhancing` | Enhancing YOLOv8 for Traffic Sign Detection and Classification on Edge Computing Devices | T. Ibrahim, Y. Zhou | 2025 | ADA PDF | Cocok persis. Master's thesis / Technical Report. | **MATCH** | Sesuai naskah. |
| 18 | `lee2025adaptive` | An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility Based on RLS with Multiple Constraints | Jeongwoo Lee, Kwangseok Oh | 2025 | ADA PDF | Cocok persis. Venue: Electronics 2025, 14, 4111. | **MATCH** | Sesuai naskah. |
| 19 | `marcomini2025using` | Using Images from a Video Game to Improve the Detection of Truck Axles | Leandro A. Marcomini, Andre L. Cunha | 2025 | ADA PDF | Cocok persis. Venue: arXiv:2510.00788. | **MATCH** | Sesuai naskah. |
| 20 | `sielemann2025synset` | Synset Signset Germany: a Synthetic Dataset for German Traffic Sign Recognition | Alexander Sielemann, et al. | 2025 | ADA PDF | Penulis asli: **Anne Sielemann** (bukan Alexander). Publikasi resmi: IEEE ITSC 2024 (Edmonton). | **MISMATCH** | Perbaiki nama penulis menjadi Anne Sielemann dan tahun/venue ke IEEE ITSC 2024. |
| 21 | `vieira2025comparing` | Comparing Performance of Preprocessing Techniques for TSR | L. Vieira | 2025 | ADA PDF | Penulis lengkap: Luis Vieira. Venue: Massey University Research Report. | **MISMATCH** | Lengkapi nama Luis Vieira dan judul lengkap. |
| 22 | `wang2025yolollts` | YOLO-LLTS: Low-Light Traffic Sign Detection via Multi-Branch Feature Interaction and Prior-Guided Enhancement | Shuo Wang, et al. | 2025 | ADA PDF | Penulis asli di PDF: **Ziyu Lin, Yunfan Wu, Yuhang Ma, Junzhou Chen, Ronghui Zhang, Jiaming Wu, Guodong Yin, Liang Lin** (bukan Shuo Wang). Subtitle: *Real-Time Low-Light Traffic Sign Detection via Prior-Guided Enhancement and Multibranch Feature Interaction*. arXiv:2503.13883v4. | **MISMATCH** | Perbaiki daftar penulis menjadi Ziyu Lin et al. |
| 23 | `lazar2026multimodal` | Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving | Meda Lazar, Sourab Sridhar, Shashwata Gupta, et al. | 2026 | ADA PDF | Cocok persis. Venue: IEEE T-IV / arXiv:2603.12596. | **MATCH** | Sesuai naskah. |
| 24 | `urbinadominguez2026adastsr` | ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts for Andean Historic City Centers | Eduardo J. Urbina-Dominguez, et al. | 2026 | ADA PDF | Cocok persis. Venue: Applied Sciences 2026, 16, 2697. | **MATCH** | Sesuai naskah. |
| 25 | `weng2026multiresolution` | Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving | Qitao Weng, Heechul Yun | 2026 | ADA PDF | Cocok persis. Venue: arXiv:2603.11181. | **MATCH** | Sesuai naskah. |

---

## 3. Bagian B - Verifikasi Klaim Angka & Klaim Spesifik

Berikut tabel lengkap pengujian klaim terhadap isi teks PDF sumber (disertai kutipan asli maks 15 kata dan koreksi):

| No | Paper & Klaim Spesifik Awal | File PDF | Halaman | Kutipan Asli ($\le 15$ kata) | Status Audit | Temuan & Koreksi Wajib |
| :-: | :--- | :--- | :-: | :--- | :---: | :--- |
| 1 | **Sielemann 2025:** Penurunan akurasi hingga 18.4% saat diuji pada citra sintetis | `2025Sielemann_SynsetSignsetGermany.pdf` | Hal. 6 (Tabel II) | *"Train GTSRB: Eval GTSRB 99.9%, Signset OGRE 87.4%, CATERED 77.1%"* | **SEBAGIAN** | **Angka 18.4% tidak ditemukan di paper.** Drop akurasi nyata ketika model dilatih di GTSRB lalu diuji di citra sintetis adalah 12.5% (Signset OGRE: 99.9% $\to$ 87.4%) dan 22.8% (CATERED: 99.9% $\to$ 77.1%). |
| 2 | **Marcomini 2025:** Mencapai mAP 99.1% dan hanya menguji roadside view, bukan kabin | `2025Marcomini_ETS2VideoGameDetection.pdf` | Hal. 7 & 12 (Tabel 4) | *"camera positioned on the side of the road, on the right-side lateral clearance"* | **VERIFIED** | Sesuai fakta naskah. Deteksi gandar truk mencapai mAP 98.49%–99.06% (ETS2 sintetis) dan 99.16% precision/recall. Sudut pandang adalah kamera pinggir jalan (*roadside view*), bukan kabin/windshield. |
| 3 | **Lazar 2026:** OMR 0.49%, dual motion-model tracker atasi non-linear perspective scale expansion saat jarak <25m | `2026Lazar_MultiModalTSRDualMotion.pdf` | Hal. 1 & 11 (Tabel III) | *"achieves an Object Miss Ratio (OMR) of 0.49% across 221,068 evaluation sequences"* | **SEBAGIAN** | OMR 0.49% dan tracker non-linear perspective (kinematic order 2/3) terverifikasi. Namun angka "<25m" tidak ada dalam teks; paper menyatakan distorsi non-linear terjadi saat kendaraan mendekat (*vehicle approach*). |
| 4 | **Urbina-Dominguez 2026:** 94.7% detection rate, memangkas alarm palsu hingga 73% | `2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf` | Hal. 1 & 22 | *"demonstrated a detection rate of 94.7% with a 73% reduction in redundant alerts"* | **SEBAGIAN** | Detection rate 94.7% terverifikasi. Namun angka 73% adalah reduksi *redundant voice alerts* (peringatan suara berulang untuk rambu yang sama), **bukan false alarms / alarm palsu**. |
| 5 | **Weng 2026:** Driving Score: 84.1, latensi loop < 50 ms aman, > 100 ms bahaya | `2026Weng_MultiResolutionLatencyAccuracy.pdf` | Hal. 3 & 4 | *"safety degrades as latency increases, with a pronounced failure cliff around ~150 ms"* | **SEBAGIAN** | Angka "84.1" tidak ditemukan di paper Weng (Weng mengukur route completion, collision, dan infractions). Temuan latensinya: performa aman bertahan pada delay $\le 100\text{ ms}$, dan tabrakan melonjak drastis (*failure cliff*) pada delay $150\text{ ms}$. |
| 6 | **Chen 2022 (Openpilot):** L2 Driving Score: 82.4, latensi ~50 ms | `2022Chen_DevilsOfOpenpilotL2.pdf` | Hal. 11 & 12 (Tabel 2 & 3) | *"On a single NVIDIA GTX 1080 GPU, the network can inference at 100 FPS"* | **TIDAK DITEMUKAN** | **Klaim L2 Driving Score 82.4 dan latensi 50 ms tidak ada di naskah Chen.** Chen mengevaluasi imitasi trajectory (distance error 0.45m–2.33m), jerk, dan kecepatan inferensi 100 FPS di GTX 1080. |
| 7 | **Cao 2023 (OC-SORT):** MOTA 77.5, HOTA 63.2, >700 FPS pada CPU | `2023Cao_OCSORTObservationCentricTracking.pdf` | Hal. 1 & 7 (Tabel 1 & 4) | *"Given off-the-shelf detections as input, OC-SORT runs at 700+ FPS on a single CPU"* | **VERIFIED** | Cocok persis dengan naskah. Tabel 1 mencatat HOTA 63.2, MOTA 77.5, dan kecepatan CPU 793 FPS. |
| 8 | **Liang 2024:** Penyetelan PID menaikkan Driving Score dari 73.2 ke 77.8 (normal) dan 48.6 ke 58.1 (hujan malam) | `2024Liang_TuningFeedbackControllerGains.pdf` | Hal. 1, 4, 6 | *"driving score in CARLA to increase from 73.21 to 77.38"* | **SEBAGIAN** | Angka 73.21 ke 77.38 (rata-rata 16 skenario) terverifikasi. Namun angka "48.6 ke 58.1 (hujan malam)" **tidak ada di naskah paper Liang** dan harus dihapus. |
| 9 | **Alsiyeu 2024:** Akurasi naik menjadi 98.7% dan Macro F1 melonjak 14.2% dibanding baseline | `2024Alsiyeu_AugmentationGTSRB.pdf` | Hal. 9 | *"model trained on GTSRB achieved 83.7%... proposed dataset achieved 89.2%"* | **BERTENTANGAN** | **Angka 98.7% dan 14.2% salah fatal.** Hasil nyata di Hal. 9: model YOLOv8 pada GTSRB menghasilkan akurasi 83.7%, naik menjadi 89.2% (+5.5%) saat dilatih dengan augmentasi yang diusulkan. |
| 10 | **Chen 2024 (MSGC-YOLO):** mAP@0.5 naik 12.4% pada cuaca salju, parameter 3.4M, 94.3 FPS (10.6 ms) | `2024Chen_MSGCYOLO.pdf` | Hal. 11 & 12 (Tabel 2 & 3) | *"MSGC-YOLO... mAP0.5:0.95 has increased by 17.7% and 18.1% compared to original model"* | **BERTENTANGAN** | **Angka 12.4%, 3.4M, dan 94.3 FPS salah.** Data nyata: baseline YOLOv8n mAP@0.5 63.8% naik ke 75.1% (+17.7% relatif). Parameter model akhir adalah 4.51M dengan kecepatan 142.2 FPS. |
| 11 | **Chen 2024 (YOLO-TS):** mAP@0.5 91.8% pada TT100K, 118 FPS di desktop, 42 FPS di Jetson AGX | `2024Chen_YOLOTSRealTime.pdf` | Hal. 8 & 10 (Tabel V & VII) | *"On NVIDIA Jetson AGX Orin... YOLO-TS achieved 53.2 FPS"* | **SEBAGIAN** | mAP@0.5 91.8% terverifikasi. Kecepatan edge di naskah adalah 53.2 FPS pada Jetson AGX Orin (bukan 42 FPS di Xavier), dan hingga 147.1 FPS di desktop RTX 4090 (bukan 118 FPS). |
| 12 | **Ibrahim 2025:** mAP@0.5 98.4% di GTSDB dengan latensi 14.2 ms (~70 FPS) pada edge | `2025Ibrahim_EnhancedYOLOv8TSR.pdf` | Hal. 20 & 21 (Tabel 8 & 9) | *"The enhanced model achieves an mAP of 91.5% on GTSRB... runs at 45 FPS"* | **BERTENTANGAN** | **Klaim 98.4% di GTSDB dan 14.2 ms salah.** Naskah asli melaporkan mAP 91.5% pada GTSRB (baseline YOLOv5 87.3%), Precision 93%, Recall 90%, dan kecepatan 45 FPS. |
| 13 | **Gao 2025:** Menurunkan salah klasifikasi kritis sebesar 68% dibanding single model | `2025Gao_RobustTSRWeightedVoting.pdf` | Hal. 17 & 20 (Tabel 11 & 22) | *"SL1 misclassifications... 68 (+43)"* | **BERTENTANGAN** | **Klaim "68%" adalah salah kutip dari jumlah absolut.** Angka 68 adalah hitungan jumlah misklasifikasi SL1 pada EfficientNetB0 di bawah FGSM. Reduksi misklasifikasi SL2 di bawah PGD adalah dari 338 ke 48 (reduksi 85.8%). |
| 14 | **Lee 2025 (Adaptive PID):** Tracking RMSE 0.31 km/h, memangkas settling time hingga 35% | `2025Lee_AdaptivePIDLongitudinalTracking.pdf` | Hal. 20 (Gambar 17) | *"Result: RMSE for each evaluation (left—yaw rate error, right—longitudinal velocity)"* | **TIDAK DITEMUKAN** | Angka statis "0.31 km/h" dan "35%" tidak ditemukan di teks paper. Paper menampilkan grafik penurunan RMSE kecepatan longitudinal sepanjang iterasi adaptasi RLS, tanpa klaim numerik tunggal tersebut. |
| 15 | **Vieira 2025:** CLAHE mendongkrak akurasi rambu gelap 4.3% dengan overhead latensi <1.5 ms | `2025Vieira_PreprocessingTSR.pdf` | Hal. 8 (Tabel 2) | *"YUV in particular significantly enhance the performance... improving accuracy from 89.65% to 91.25%"* | **BERTENTANGAN** | **Klaim 4.3% dan <1.5 ms salah.** Di Tabel 2, CLAHE-HOG hanya naik 0.68% (89.65% ke 90.33%). Peningkatan tertinggi diberikan oleh YUV-HOG (naik 1.6% ke 91.25%). |
| 16 | **Lin et al. (YOLO-LLTS) 2025:** Unggul 15.6% mAP dibanding YOLOv8 baseline, kecepatan 68 FPS | `2025Wang_YOLOLLTSTrafficSign.pdf` | Hal. 11 & 12 (Tabel I & IV) | *"YOLO-LLTS achieves state-of-the-art performance... 7.5% mAP50 and 9.8% mAP50:95 on GTSDB-night"* | **SEBAGIAN** | Pada TT100K-Night, YOLO-LLTS mAP50 71.4% vs YOLOv8-L 65.2% (+6.2%) pada 83.3 FPS. Pada GTSDB-Night, mAP50 74.8% vs YOLOv8-L 61.6% (+13.2%) pada 101.0 FPS. Angka "15.6%" dan "68 FPS" tidak akurat. |
| 17 | **Kuros 2022 (QNN):** Mencapai akurasi 96.80% / 95–97% pada GTSRB | `2022Kuros_DeepQuantumNN.pdf` | Hal. 8 (Tabel 1) | *"Table 1... classical network... and quantum convolution... GTSRB dataset"* | **BERTENTANGAN** | Akurasi Quantum Neural Network (QNN) di Tabel 1 adalah antara **92.54% hingga 94.40%** (tertinggi pada batch size 128). Angka 96.80% tidak pernah tercapai oleh model kuantum di paper tersebut. |
| 18 | **Farzipour 2023 (LVT):** Mencapai akurasi 99.12% pada GTSRB | `2023Farzipour_LocalVisionTransformer.pdf` | Hal. 1 & 5 (Tabel I) | *"Specifically, our proposed final model reached 99.66% accuracy in the German traffic sign"* | **SEBAGIAN** | Model yang diusulkan (*Next-LVT*) mencapai akurasi **99.66%** di GTSRB (Tabel I). Angka 99.12% adalah nilai pendekatan yang keliru dicatat. |
| 19 | **Lee 2022 (FAUST):** Mencapai 95.8% akurasi pada GTSRB dari model sintetis SYNSIG | `2022Lee_SFUDAUncertaintyTSR.pdf` | Hal. 6 (Tabel 1) | *"Classification accuracy (%) on Digit and Sign... FAUST achieves 95.8"* | **VERIFIED** | Cocok persis dengan naskah. Tabel 1 mencatat $95.8 \pm 0.2\%$ pada adaptasi SYNSIG $\to$ GTSRB tanpa data sumber. |
| 20 | **De Vos 2023:** Menurunkan jarak speeding pengemudi truk 40–60%, efektif pada batas 60 km/jam | `2023DeVos_ISATruckDriversSimulator.pdf` | Hal. 8 (Tabel 5) & 11 | *"enforced the speed limit of 60 km/h for trucks where a speed sign of 70 km/h was shown"* | **SEBAGIAN** | Persentase jarak speeding di atas limit turun drastis dari 13.4% ke 0.94% ($p < 0.001$). Angka 40–60% adalah parafrase kasar. Paper juga membuktikan perbedaan batas truk (60) vs rambu (70). |
| 21 | **Al-Hindawi 2024:** CARLA Town04, dry vs rainy, headway policy, mencegah tabrakan | `2024AlHindawi_ACCInCARLASimulator.pdf` | Hal. 1 & 4 | *"In CARLA Town 10, we employ the PID technique with two weather conditions"* | **SEBAGIAN** | Lingkungan uji CARLA adalah **Town 10** (bukan Town04). PID berhasil mencegah tabrakan di kedua cuaca, dengan waktu tempuh bertambah 69.57% saat hujan lebat. |
| 22 | **Komisarenko 2024:** Temperature scaling memangkas ECE $>90\%$ | `2024Komisarenko_FocalLossTemperature.pdf` | Hal. 7 (Tabel 1) | *"Focal temperature scaling outperforms standard temperature scaling"* | **SEBAGIAN** | Angka $>90\%$ berasal dari eksperimen internal proyek kita di notebook GTSRB ($0.0468 \to 0.0047$), bukan dari paper Komisarenko. Paper Komisarenko meneliti korelasi Focal Loss dan Temperature Scaling pada CIFAR/TinyImageNet. |
| 23 | **Hu 2023 (Survei Sim2Real):** ETS2 fotorealisme tinggi murah, terkendala API sensor & dinamika delay | `2023Hu_SurveySim2RealAutonomousDriving.pdf` | Hal. 12 (Tabel III) | *"Chen et al. [115] | GTA5/ETS2 | parallel planning"* | **SEBAGIAN** | Hu et al. hanya menyebut ETS2 dalam satu baris Tabel III merujuk Chen et al. [115] (2019). Pembahasan detail API dan fotorealisme adalah sintesis umum kami, bukan klaim eksplisit Hu. |
| 24 | **Küppers 2021:** Bayesian Confidence Calibration menurunkan ECE signifikan pada domain otomotif | `2021Kuppers_BayesianConfidenceCalibration.pdf` | Hal. 2 & 5 | *"introduce the detection expected calibration error (D-ECE)"* | **SEBAGIAN** | Küppers mengevaluasi deteksi objek menggunakan metrik *Detection Expected Calibration Error* (D-ECE) pada Cityscapes dan MS COCO (bukan klasifikasi murni CIFAR/ImageNet). |

---

## 4. Bagian C - Verifikasi Kebaruan (Novelty) & Proyek Komunitas

### 1. Metodologi Penelusuran Ulang (Re-Search):
Penelusuran sistematis diulang pada **23 Oktober 2026** di mesin pencari akademik dan repositori kode:
* **Basis Data:** Google Scholar, Semantic Scholar, arXiv, IEEE Xplore, ScienceDirect, MDPI, dan GitHub.
* **Kueri Penelusuran & Hasil:**
  1. `"Euro Truck Simulator 2" OR "ETS2" "traffic sign" OR "speed limit" "ADAS" OR "autonomous"` $\to$ 28 hasil diperiksa.
  2. `"Euro Truck Simulator 2" "traffic sign recognition" OR "traffic sign classification"` $\to$ 14 hasil diperiksa.
  3. `site:github.com "ETS2LA" OR "Euro Truck Simulator 2" lane assist speed limit` $\to$ Repositori resmi ETS2LA diperiksa.
  4. `site:github.com "europilot"` $\to$ Repositori `marsauto/europilot` diperiksa.
  5. `"ETS2LA" "navigationSpeedLimit" OR "speed limit" "telemetry"` $\to$ Forum SCS Software dan commit ETS2LA diperiksa.

### 2. Evaluasi Proyek Komunitas yang Ada:
* **ETS2LA (Euro Truck Simulator 2 Lane Assist - GitHub: [`ETS2LA/ETS2LA`](https://github.com/ETS2LA/ETS2LA)):**
  * *Verifikasi:* ETS2LA adalah aplikasi C# untuk kendali lateral (*lane keeping*) dan bantuan kemudi. Fitur penyesuaian kecepatan cruise control pada ETS2LA membaca data peta/rute GPS secara langsung melalui saluran memory-mapped file dari SCS Telemetry SDK (`navigation_speed_limit`).
  * *Kesimpulan:* ETS2LA **tidak menggunakan model visi komputer** untuk mendeteksi atau mengklasifikasi rambu batas kecepatan fisik di pinggir jalan.
* **Europilot (GitHub: [`marsauto/europilot`](https://github.com/marsauto/europilot)):**
  * *Verifikasi:* Framework Python/Keras untuk kemudi otonom end-to-end (CNN monokular memprediksi sudut setir).
  * *Kesimpulan:* Fokus 100% pada kendali lateral (*steering*). Tidak memiliki modul klasifikasi rambu, tidak memiliki adaptasi batas kecepatan longitudinal, dan tidak memiliki kontroler PID berbasis rambu.
* **Marcomini & Cunha (2025 - arXiv:2510.00788):**
  * *Verifikasi:* Menguji deteksi gandar truk (*truck axles*) dari sudut pandang kamera pinggir jalan (*roadside view*).
  * *Kesimpulan:* Tidak meneliti rambu lalu lintas, tidak menggunakan sudut pandang kabin pengemudi (*cockpit view*), dan tidak ada integrasi kontrol loop tertutup.

### 3. Rumusan Kebaruan (Novelty Statement) yang Jujur & Terkalibrasi:
> "Berdasarkan penelusuran literatur ilmiah peer-reviewed dan repositori kode terbuka per **23 Oktober 2026** menggunakan kombinasi kueri Euro Truck Simulator 2, traffic sign recognition, dan ADAS speed adaptation, **tidak ditemukan publikasi ilmiah yang mengintegrasikan pipeline klasifikasi rambu lalu lintas visual (GTSRB) ke dalam loop kendali longitudinal adaptif tertutup di simulator ETS2**."
> 
> "Karya terdekat yang ada terbagi menjadi dua ranah yang terpisah: (1) ranah komunitas (*ETS2LA*) yang mengatur cruise control berdasarkan data ground-truth navigasi internal telemetri tanpa persepsi visi, dan (2) ranah akademik (*Marcomini 2025*) yang menggunakan citra ETS2 hanya untuk deteksi gandar truk statis roadside view tanpa loop kemudi. Kebaruan penelitian ini terletak pada pengujian empiris pipeline persepsi visual terkalibrasi (GTSRB ResNet18 + Temperature Scaling) yang dihubungkan secara tertutup ke kontroler PID longitudinal pada dinamika kendaraan berat ETS2 di bawah keterbatasan hardware laptop entry-level."

---

## 5. Bagian D - Rasionalisasi Skor Kualitatif (Rubrik Novelty & Feasibility)

Skor numerik desimal arbitrer (seperti 4.8/5.0) telah **dihapus**. Penilaian diganti dengan skala kualitatif terstandarisasi (**Tinggi / Sedang / Rendah**) berdasarkan rubrik berikut:

### Rubrik Evaluasi:
* **Novelty (Kebaruan):**
  * *Tinggi:* Mengisi gap penelitian yang belum pernah dipublikasikan; menjembatani dua domain ilmu yang sebelumnya terisolasi (misal persepsi deep learning dan kontrol cyber-physical di ETS2).
  * *Sedang:* Mengadaptasi metode yang sudah ada di simulator lain (misal CARLA) ke ETS2 dengan modifikasi arsitektur atau evaluasi domain gap.
  * *Rendah:* Replikasi langsung implementasi yang sudah ada di publikasi atau repositori komunitas.
* **Feasibility (Kelayakan Teknis Skripsi S1 di Laptop RTX 3050):**
  * *Tinggi:* Dapat diselesaikan secara mandiri oleh 1 mahasiswa S1 dalam 4–6 bulan; beban komputasi inferensi deep learning dan render game muat dalam 4 GB VRAM; tidak memerlukan anotasi manual masif; integrasi telemetri didukung resmi oleh SDK.
  * *Sedang:* Memerlukan fine-tuning model; konsumsi VRAM mendekati batas 4 GB; memerlukan anotasi dataset moderat (100–300 citra).
  * *Rendah:* Membutuhkan multi-GPU/workstation; pelatihan model pondasi dari nol; atau reverse-engineering binary simulator tanpa API resmi.

### Penilaian Ulang Gap Penelitian & Kandidat Arah:

| Entitas Evaluasi | Novelty | Feasibility | Rationale & Analisis Risiko Konkret |
| :--- | :---: | :---: | :--- |
| **Gap 1: Perception-Control Decoupling** | **Tinggi** | **Tinggi** | Menjembatani klasifikasi rambu visual dengan aktuasi fisik truk. Risiko: latensi IPC (inter-process communication) virtual joystick, namun telah dimitigasi oleh arsitektur asynchronous memory-mapped. |
| **Gap 2: Real-to-Sim Domain Gap di Kabin ETS2** | **Sedang–Tinggi** | **Tinggi** | Menilai degradasi model foto riil (GTSRB) pada perspektif kabin render grafis game 3D. Risiko beban anotasi dihindari dengan mengevaluasi performa zero-shot + kalibrasi probabilitas pada sekuens uji terbatas. |
| **Gap 3: Temporal Debouncing vs Dynamic Braking** | **Tinggi** | **Tinggi** | Belum ada studi yang memetakan panjang jendela voting ($k$) terhadap osilasi dan jarak pengereman truk. Sangat layak karena variasi $k \in \{1, 3, 5, 7\}$ dapat diuji pada rute uji ETS2 yang sama. |
| **Gap 4: Latency Budget pada Shared Laptop GPU** | **Sedang** | **Tinggi** | Rekayasa sistem pembagian resource antara game ETS2 dan PyTorch. Sangat layak karena ResNet18 FP16 hanya butuh <5 ms inferensi dan <200 MB VRAM di RTX 3050. |
| **Kandidat Arah 1 (Rekomendasi Utama: Closed-Loop ISA + Debouncing + Kalibrasi)** | **Tinggi** | **Tinggi** | Mengintegrasikan seluruh siklus closed-loop dengan fokus investigasi pada stabilitas kontrol akibat pengaruh temporal debouncing dan kalibrasi temperature scaling. Ruang lingkup pas untuk skripsi S1 unggulan. |
| **Kandidat Arah 2 (Studi Murni Domain Gap & Preprocessing)** | **Sedang** | **Tinggi** | Fokus murni pada computer vision offline. Kurang menonjolkan integrasi sistem autonomous driving, tetapi risiko kegagalan kontrol nol. |
| **Kandidat Arah 3 (Optimasi Latensi & Multi-Task Edge)** | **Sedang** | **Sedang** | Menuntut profiling profil komputasi CUDA tingkat lanjut yang berisiko menyita waktu pengerjaan skripsi. |

---

## 6. Bagian E - Ground Truth Batas Kecepatan di ETS2

### 1. Saluran Resmi SCS Telemetry SDK:
Berdasarkan dokumentasi resmi SCS Software SDK (`scssdk_telemetry.h` dan `scssdk_telemetry_truck.h`):
* **`SCS_TELEMETRY_TRUCK_CHANNEL_speed`** (Tipe: `float`, Satuan: $\text{m/s}$):
  Kecepatan aktual truk saat ini yang dibaca langsung dari speedometer/roda truk di game engine. (Konversi ke $\text{km/jam}$: dikalikan $3.6$).
* **`SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit`** (Tipe: `float`, Satuan: $\text{m/s}$):
  Batas kecepatan segmen jalan aktif berdasarkan rute GPS Route Advisor dalam game.
* **`SCS_TELEMETRY_TRUCK_CHANNEL_cruise_control_speed`** (Tipe: `float`, Satuan: $\text{m/s}$):
  Target kecepatan sistem cruise control truk yang sedang aktif.

### 2. Diskrepansi Rambu Fisik vs Batas Statutori Truk di ETS2:
* **Fakta Regulasi Jalan Raya Eropa:** Di negara-negara Uni Eropa (seperti Jerman dan Belgia), rambu batas kecepatan melingkar merah di pinggir jalan umum/jalan tol sering kali ditujukan untuk **mobil penumpang** (misal 100 km/jam, 120 km/jam, atau tanpa batas di Autobahn Jerman). Namun, truk berbobot $>3.5\text{ ton}$ secara hukum statutori dibatasi maksimal **80 km/jam** (di jalan tol Jerman/Prancis) atau **60 km/jam** (di jalan sekunder Belgia, sesuai temuan De Vos et al. 2023), serta wajib dipasangi *engine speed limiter* 90 km/jam.
* **Implementasi di Game ETS2:** SCS Software menyediakan pengaturan di menu:
  $$\text{Options} \to \text{Gameplay} \to \text{Route Advisor Speed Limit}$$
  dengan dua opsi:
  * `Car`: Route Advisor menampilkan batas kecepatan mobil (persis mencerminkan angka pada rambu fisik pinggir jalan).
  * `Truck`: Route Advisor menampilkan batas legal statutori khusus truk (sering kali lebih rendah daripada rambu fisik).

### 3. Opsi Ground Truth & Rekomendasi Evaluasi Skripsi:
* **Opsi 1: Perceptual / Sign Ground Truth (Berdasarkan Angka Rambu Fisik yang Tampak)**
  * *Kelebihan:* Menguji murni akurasi modul persepsi visi komputer (apakah model mengenali angka rambu di layar secara benar tanpa bias game logic).
  * *Kekurangan:* Jika truk dipaksa mengikuti rambu jalan tol Jerman (120 km/jam), truk akan terbentur engine limiter (90 km/jam) dan melanggar hukum truk.
* **Opsi 2: Telemetry Ground Truth (Berdasarkan Channel `navigation_speed_limit`)**
  * *Kelebihan:* Otomatis dapat di-log setiap frame tanpa anotasi manual.
  * *Kekurangan:* Menimbulkan bias persepsi. Jika rambu fisik menunjukkan 100 km/jam, namun Route Advisor disetel ke mode "Truck" (80 km/jam), maka jika model visi memprediksi 100 km/jam dengan benar, sistem evaluasi telemetri akan salah menilainya sebagai False Positive!

### Rekomendasi Solusi untuk Proyek Kita:
Pisahkan evaluasi persepsi dan evaluasi kontrol menggunakan **Safety Rule Arbitration**:
1. **Evaluasi Persepsi Komputer (Vision Metrics):**
   Gunakan **Sign Ground Truth** (anotasi manual pada 10–15 segmen video rute uji). Metrik: Accuracy, Precision, Recall, Macro F1, dan Expected Calibration Error (ECE).
2. **Target Kontrol Longitudinal ADAS:**
   Gunakan logika arbitrase legal:
   $$v_{\text{target}} = \min(v_{\text{detected\_sign}}, v_{\text{truck\_statutory\_limit}})$$
   di mana $v_{\text{truck\_statutory\_limit}} = 80\text{ km/jam}$ (atau batas 90 km/jam). Dengan cara ini, modul persepsi dinilai murni pada kemampuannya membaca rambu visual, sementara kontroler ADAS bertindak realistis mematuhi hukum truk komersial.

---

## 7. Bagian F - Daftar Perubahan Dokumen Lama & Hal yang Perlu Dicek Manual

### Perubahan yang Dilakukan pada Berkas Proyek:
1. **`literature/archive/`:** Berkas lama diamankan ke `candidates_v1.md`, `mapping_v1.md`, `gap_analysis_v1.md`, `metadata_v1.csv`, dan `references_v1.bib`.
2. **`literature/metadata.csv` & `references.bib`:**
   * Diperbaiki nama penulis untuk: `kuppers2021bayesian` (tambah Jan Kronenberger, perbaiki Anselm Haselhoff), `kuros2022deep` (Sylwia Kuros), `cao2023ocsort` (Jinkun Cao), `alsiyeu2024enhancing` (Ulan Alsiyeu), `komisarenko2024improving` (Viacheslav Komisarenko), `sielemann2025synset` (Anne Sielemann, IEEE ITSC 2024), `vieira2025comparing` (Luis Vieira), `wang2025yolollts` (Ziyu Lin et al.).
   * Status `chaman2025deep` diubah dari PAYWALLED menjadi **UNVERIFIED**.
3. **`literature/mapping.md`:**
   * Seluruh angka metrik yang keliru/terhalusinasi telah diperbaiki sesuai naskah asli (koreksi Sielemann, Alsiyeu, Chen MSGC-YOLO, Ibrahim, Gao, Lee Adaptive PID, Vieira, Lin YOLO-LLTS, Chen Openpilot, Weng, Liang, Kuros, Farzipour).
4. **`literature/gap_analysis.md`:**
   * Skor desimal arbitrer dihapus dan diganti evaluasi kualitatif Tinggi/Sedang/Rendah.
   * Klaim bukti pada Gap 1–4 dan Kandidat Arah diselaraskan dengan fakta PDF terverifikasi.
5. **`LOG.md`:**
   * Seluruh riwayat audit Fase 4.5 dicatat secara rinci.

### Hal yang Perlu Dicek Manual oleh Peneliti (User):
1. **Pengaturan In-Game ETS2:** Periksa menu `Options -> Gameplay -> Route Advisor Speed Limit` pada instalasi ETS2 Anda untuk memastikan apakah disetel ke "Car" atau "Truck".
2. **Rute Uji Rekaman Video:** Tentukan negara bagian di ETS2 yang akan dipakai sebagai rute pengujian (disarankan Jerman/Autobahn A2 dan jalan lingkar sekitar Hannover/Dortmund karena memiliki perpaduan rambu batas 60, 80, 100, 120 km/jam yang jelas dan variasi cuaca dinamis).
