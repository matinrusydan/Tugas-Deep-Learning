# Laporan Verifikasi & Audit Literatur (Verification Report) - Edisi Revisi Fase 4.7
**Tanggal Audit:** 23 Oktober 2026
**Status Audit:** SELESAI & DIPERBAIKI (Verifikasi Mekanis API & Audit Naskah Ketat)

---

## 1. Ringkasan Eksekutif Hasil Audit Mekanis (Fase 4.7)

Pada Fase 4.7, verifikasi dilakukan secara mekanis menggunakan pemanggilan jaringan langsung terhadap **Crossref API** (`api.crossref.org/works/<doi>`) dan **arXiv API** (`export.arxiv.org/api/query?id_list=<id>`). Tidak ada pemblokiran sandbox; seluruh endpoint API akademik merespons dengan kode HTTP 200 (atau HTTP 404 untuk pengenal yang tidak terdaftar).

### Statistik Ringkasan Hasil Script (Dihitung Mekanis dari metadata.csv):
* **Total Literatur Terdata:** 25 paper.
* **Klasifikasi Tingkat Bukti Ilmiah (`tingkat_bukti`):**
  * **Peer-Reviewed (Jurnal / Prosiding Konferensi Resmi):** **15 paper** (Küppers 2021, Kuros 2022, Lee 2023, Cao 2023, Farzipour 2023, Hu 2024, De Vos 2023, Chen 2025 [YOLO-TS], Chen 2024 [MSGC-YOLO], Komisarenko 2024, Liang 2024, Lee 2025, Sielemann 2024, Lin 2025 [YOLO-LLTS], Urbina-Dominguez 2026).
  * **Preprint (arXiv):** **7 paper** (Chen 2022 [Openpilot], Al-Hindawi 2024, Alsiyeu 2024, Gao 2025, Marcomini 2025, Lazar 2026, Weng 2026).
  * **Tesis / Laporan Riset Institusi (Non-Peer-Reviewed):** **2 paper** (Ibrahim 2025 [Master's Thesis], Vieira 2025 [Research Project Report]).
  * **Tidak Terverifikasi:** **1 paper** (Chaman 2025, DOI HTTP 404).
* **Hasil Verifikasi Identifier API Mekanis:**
  * **COCOK (MATCH):** **22 paper** (15 terverifikasi langsung via Crossref API, 7 terverifikasi via arXiv API).
  * **NON-DOI (Tesis / Laporan Institusi):** **2 paper** (Ibrahim 2025, Vieira 2025).
  * **UNVERIFIED (HTTP 404 pada Crossref & doi.org):** **1 paper** (`chaman2025deep`).
* **Verifikasi Klaim Kuantitatif Bagian B (24 Baris Klaim):**
  * **VERIFIED (Sesuai persis naskah):** 3 klaim.
  * **SEBAGIAN (Angka benar, konteks/interpretasi draf awal dikoreksi):** 13 klaim.
  * **BERTENTANGAN (Angka salah kutip / tertukar):** 6 klaim.
  * **TIDAK DITEMUKAN DI PAPER:** 2 klaim.
  * *Total baris:* $3 + 13 + 6 + 2 = 24$.

---

## 2. Bagian A - Tabel Verifikasi Mekanis Identifier (Crossref API & arXiv API)

Tabel berikut menyajikan hasil perbandingan mekanis antara judul di `metadata.csv` dengan respon langsung endpoint Crossref / arXiv API:

| No | ID Sitasi | Judul di metadata.csv | Judul Hasil Panggilan API (Crossref / arXiv) | Identifier Digunakan | Status Kecocokan Mekanis |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | `kuppers2021bayesian` | Bayesian Confidence Calibration for Epistemic Uncertainty Modelling | Bayesian Confidence Calibration for Epistemic Uncertainty Modelling | `Crossref:10.1109/iv48863.2021.9575841` | **COCOK (MATCH)** |
| 2 | `chen2022openpilot` | Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot | Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot | `arXiv:2206.08176` | **COCOK (MATCH)** |
| 3 | `kuros2022deep` | Traffic Sign Classification Using Deep and Quantum Neural Networks | Traffic Sign Classification Using Deep and Quantum Neural Networks | `Crossref:10.1007/978-3-031-22025-8_4` | **COCOK (MATCH)** |
| 4 | `lee2022faust` | Feature Alignment by Uncertainty and Self-Training for Source-Free Unsupervised Domain Adaptation | Feature Alignment by Uncertainty and Self-Training for Source-Free Unsupervised Domain Adaptation | `Crossref:10.1016/j.neunet.2023.02.009` | **COCOK (MATCH)** |
| 5 | `cao2023ocsort` | Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking | Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking | `Crossref:10.1109/CVPR52729.2023.00934` | **COCOK (MATCH)** |
| 6 | `farzipour2023local` | Traffic Sign Recognition Using Local Vision Transformer | Traffic Sign Recognition Using Local Vision Transformer | `Crossref:10.1109/ICCKE60553.2023.10326288` | **COCOK (MATCH)** |
| 7 | `hu2023survey` | How Simulation Helps Autonomous Driving: A Survey of Sim2real, Digital Twins, and Parallel Intelligence | How Simulation Helps Autonomous Driving: A Survey of Sim2real, Digital Twins, and Parallel Intelligence | `Crossref:10.1109/TIV.2023.3312777` | **COCOK (MATCH)** |
| 8 | `devos2023effectiveness` | The Effectiveness of an Intelligent Speed Assistance System with Real-Time Speeding Interventions for Truck Drivers: A Belgian Simulator Study | The Effectiveness of an Intelligent Speed Assistance System with Real-Time Speeding Interventions for Truck Drivers: A Belgian Simulator Study | `Crossref:10.3390/su15065226` | **COCOK (MATCH)** |
| 9 | `alhindawi2024evaluation` | Evaluation and Optimization of Adaptive Cruise Control in Autonomous Vehicles Using CARLA Simulator | Evaluation and Optimization of Adaptive Cruise Control in Autonomous Vehicles using the CARLA Simulator: A Study on Performance under Wet and Dry Weather Conditions | `arXiv:2405.01504` | **COCOK (MATCH)** |
| 10 | `alsiyeu2024enhancing` | Enhancing Traffic Sign Recognition with Tailored Data Augmentation: A Comparative Study of Imbalanced GTSRB Dataset | Enhancing Traffic Sign Recognition with Tailored Data Augmentation: Addressing Class Imbalance and Instance Scarcity | `arXiv:2406.03576` | **COCOK (MATCH)** |
| 11 | `chen2024yolots` | YOLO-TS: Real-Time Traffic Sign Detection With Enhanced Accuracy Using Optimized Receptive Fields and Anchor-Free Fusion | YOLO-TS: Real-Time Traffic Sign Detection With Enhanced Accuracy Using Optimized Receptive Fields and Anchor-Free Fusion | `Crossref:10.1109/TITS.2025.3597710` | **COCOK (MATCH)** |
| 12 | `chen2024msgcyolo` | MSGC-YOLO: An Improved Lightweight Traffic Sign Detection Model under Snow Conditions | MSGC-YOLO: An Improved Lightweight Traffic Sign Detection Model under Snow Conditions | `Crossref:10.3390/math12101539` | **COCOK (MATCH)** |
| 13 | `komisarenko2024improving` | Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness | Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness | `Crossref:10.3233/FAIA240658` | **COCOK (MATCH)** |
| 14 | `liang2024tuning` | Tuning the Feedback Controller Gains is a Simple Way to Improve Autonomous Driving Performance | Tuning the Feedback Controller Gains is a Simple Way to Improve Autonomous Driving Performance | `Crossref:10.1109/CONTROL60310.2024.10531819` | **COCOK (MATCH)** |
| 15 | `chaman2025deep` | Deep Learning-Based Speed Limit Sign Detection Integrated with PMSM FOC Drive for EV ADAS | HTTP Error 404: Not Found | `Crossref:10.48084/etasr.10741` | **UNVERIFIED (HTTP 404)** |
| 16 | `gao2025robust` | Robust and Safe Traffic Sign Recognition using N-version with Weighted Voting | Robust and Safe Traffic Sign Recognition using N-version with Weighted Voting | `arXiv:2507.06907` | **COCOK (MATCH)** |
| 17 | `ibrahim2025enhancing` | Enhancing Traffic Sign Recognition On The Performance Based On Yolov8 | Tidak ada DOI / Arsip Institusi | `None` | **NON-DOI (Tesis/Laporan)** |
| 18 | `lee2025adaptive` | An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility Based on RLS with Multiple Constraints | An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility Based on RLS with Multiple Constraints | `Crossref:10.3390/electronics14204111` | **COCOK (MATCH)** |
| 19 | `marcomini2025using` | Using Images from a Video Game to Improve the Detection of Truck Axles | Using Images from a Video Game to Improve the Detection of Truck Axles | `arXiv:2509.25644` | **COCOK (MATCH)** |
| 20 | `sielemann2025synset` | Synset Signset Germany: a Synthetic Dataset for German Traffic Sign Recognition | Synset Signset Germany: a Synthetic Dataset for German Traffic Sign Recognition | `Crossref:10.1109/ITSC58415.2024.10920175` | **COCOK (MATCH)** |
| 21 | `vieira2025comparing` | Comparing Performance of Preprocessing Techniques for Traffic Sign Recognition Using a HOG-SVM | Tidak ada DOI / Arsip Institusi | `None` | **NON-DOI (Tesis/Laporan)** |
| 22 | `wang2025yolollts` | YOLO-LLTS: Real-Time Low-Light Traffic Sign Detection via Prior-Guided Enhancement and Multibranch Feature Interaction | YOLO-LLTS: Real-Time Low-Light Traffic Sign Detection via Prior-Guided Enhancement and Multibranch Feature Interaction | `Crossref:10.1109/TIM.2025.3604925` | **COCOK (MATCH)** |
| 23 | `lazar2026multimodal` | Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving | Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving | `arXiv:2608.20874` | **COCOK (MATCH)** |
| 24 | `urbinadominguez2026adastsr` | ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts for Andean Historic City Centers | ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts for Andean Historic City Centers | `Crossref:10.3390/app16062664` | **COCOK (MATCH)** |
| 25 | `weng2026multiresolution` | Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving | Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving | `arXiv:2605.29138` | **COCOK (MATCH)** |

---

## 3. Bagian B - Verifikasi Klaim Angka & Klaim Spesifik (Tervalidasi Teks Asli)

Tabel berikut menyajikan 24 klaim spesifik yang diperiksa terhadap teks asli file PDF rujukan:

| No | Paper & Klaim Spesifik Awal | File PDF | Halaman | Kutipan Asli ($\le 15$ kata) | Status Audit | Temuan & Koreksi Wajib |
| :-: | :--- | :--- | :-: | :--- | :---: | :--- |
| 1 | **Sielemann 2024:** Penurunan akurasi hingga 18.4% saat diuji pada citra sintetis | `2025Sielemann_SynsetSignsetGermany.pdf` | Hal. 6 (Tabel II) | *"Train GTSRB: Eval GTSRB 99.9%, Signset OGRE 87.4%, CATERED 77.1%"* | **SEBAGIAN** | **Angka 18.4% tidak ditemukan di paper.** Drop akurasi nyata ketika model dilatih di GTSRB lalu diuji di citra sintetis adalah 12.5% (Signset OGRE: 99.9% $\to$ 87.4%) dan 22.8% (CATERED: 99.9% $\to$ 77.1%). |
| 2 | **Marcomini 2025:** Mencapai mAP 99.1% dan hanya menguji roadside view, bukan kabin | `2025Marcomini_ETS2VideoGameDetection.pdf` | Hal. 7 & 12 (Tabel 4) | *"camera positioned on the side of the road, on the right-side lateral clearance"* | **VERIFIED** | Sesuai fakta naskah. Deteksi gandar truk mencapai mAP 98.49%–99.06% (ETS2 sintetis) dan 99.16% precision/recall. Sudut pandang adalah kamera pinggir jalan (*roadside view*), bukan kabin/windshield. |
| 3 | **Lazar 2026:** OMR 0.49%, dual motion-model tracker atasi non-linear perspective scale expansion saat jarak <25m | `2026Lazar_MultiModalTSRDualMotion.pdf` | Hal. 1 & 11 (Tabel III) | *"achieves an Object Miss Ratio (OMR) of 0.49% across 221,068 evaluation sequences"* | **SEBAGIAN** | OMR 0.49% dan tracker non-linear perspective terverifikasi. Namun angka "<25m", "<20 ms", dan "Automotive Grade SoC" tidak ada dalam teks; paper hanya menyatakan distorsi non-linear terjadi saat kendaraan mendekat (*vehicle approach*). |
| 4 | **Urbina-Dominguez 2026:** 94.7% detection rate, memangkas alarm palsu hingga 73% | `2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf` | Hal. 1 & 22 | *"demonstrated a detection rate of 94.7% with a 73% reduction in redundant alerts"* | **SEBAGIAN** | Detection rate 94.7% terverifikasi. Namun angka 73% adalah reduksi *redundant voice alerts* (peringatan suara berulang untuk rambu yang sama), **bukan false alarms / alarm palsu**. |
| 5 | **Weng 2026:** Driving Score: 84.1, latensi loop < 50 ms aman, > 100 ms bahaya | `2026Weng_MultiResolutionLatencyAccuracy.pdf` | Hal. 3 & 4 | *"safety degrades as latency increases, with a pronounced failure cliff around ~150 ms"* | **SEBAGIAN** | Angka "84.1" tidak ditemukan di paper Weng. Weng mengevaluasi kontrol period nominal 50 ms (20 Hz); performa aman bertahan pada injected delay $\le 100\text{ ms}$, dan tabrakan melonjak drastis (*failure cliff*) pada delay $150\text{ ms}$. Atribusi "$\le 50\text{ ms}$" sebagai batas latensi aman bukan kesimpulan Weng. |
| 6 | **Chen 2022 (Openpilot):** L2 Driving Score: 82.4, latensi ~50 ms | `2022Chen_DevilsOfOpenpilotL2.pdf` | Hal. 11 & 12 (Tabel 2 & 3) | *"On a single NVIDIA GTX 1080 GPU, the network can inference at 100 FPS"* | **TIDAK DITEMUKAN** | **Klaim L2 Driving Score 82.4 dan latensi 50 ms tidak ada di naskah Chen.** Chen mengevaluasi trajectory error (0.45m–2.33m), jerk, dan kecepatan inferensi 100 FPS di GTX 1080. |
| 7 | **Cao 2023 (OC-SORT):** MOTA 77.5, HOTA 63.2, >700 FPS pada CPU | `2023Cao_OCSORTObservationCentricTracking.pdf` | Hal. 1 & 7 (Tabel 1 & 4) | *"Given off-the-shelf detections as input, OC-SORT runs at 700+ FPS on a single CPU"* | **VERIFIED** | Cocok persis dengan naskah. Tabel 1 mencatat HOTA 63.2, MOTA 77.5, dan kecepatan CPU 793 FPS. |
| 8 | **Liang 2024:** Penyetelan PID menaikkan Driving Score dari 73.2 ke 77.8 (normal) dan 48.6 ke 58.1 (hujan malam) | `2024Liang_TuningFeedbackControllerGains.pdf` | Hal. 1, 4, 6 | *"driving score in CARLA to increase from 73.21 to 77.38"* | **SEBAGIAN** | Angka 73.21 ke 77.38 (rata-rata 16 skenario) terverifikasi. Namun angka "48.6 ke 58.1 (hujan malam)" **tidak ada di naskah paper Liang** dan harus dihapus. |
| 9 | **Alsiyeu 2024:** Akurasi naik menjadi 98.7% dan Macro F1 melonjak 14.2% dibanding baseline | `2024Alsiyeu_AugmentationGTSRB.pdf` | Hal. 9 | *"model trained on GTSRB achieved 83.7%... proposed dataset achieved 89.2%"* | **BERTENTANGAN** | **Angka 98.7% dan 14.2% salah fatal.** Hasil nyata di Hal. 9: model YOLOv8 pada GTSRB menghasilkan akurasi 83.7%, naik menjadi 89.2% (+5.5%) saat dilatih dengan augmentasi yang diusulkan. |
| 10 | **Chen 2024 (MSGC-YOLO):** mAP@0.5 naik 12.4% pada cuaca salju, parameter 3.4M, 94.3 FPS (10.6 ms) | `2024Chen_MSGCYOLO.pdf` | Hal. 11 & 12 (Tabel 2 & 3) | *"MSGC-YOLO... mAP0.5:0.95 has increased by 17.7% and 18.1% compared to original model"* | **BERTENTANGAN** | **Angka 12.4%, 3.4M, dan 94.3 FPS salah.** Data nyata Tabel 2 & 3: baseline YOLOv8n mAP@0.5 63.8% naik ke **75.1%** (+17.7% relatif); mAP@0.5:0.95 naik dari 48.0% ke **56.7%** (+18.1% relatif). Parameter model akhir adalah **4.51M** dengan kecepatan **142.2 FPS**. |
| 11 | **Chen 2024 (YOLO-TS):** mAP@0.5 91.8% pada TT100K, 118 FPS di desktop, 42 FPS di Jetson AGX | `2024Chen_YOLOTSRealTime.pdf` | Hal. 8 & 10 (Tabel V & VII) | *"On NVIDIA Jetson AGX Orin... YOLO-TS achieved 53.2 FPS"* | **SEBAGIAN** | mAP@0.5 91.8% terverifikasi. Kecepatan edge di naskah adalah 53.2 FPS pada Jetson AGX Orin (bukan 42 FPS di Xavier), dan hingga 147.1 FPS di desktop RTX 4090 (bukan 118 FPS). |
| 12 | **Ibrahim 2025:** mAP@0.5 98.4% di GTSDB dengan latensi 14.2 ms (~70 FPS) pada edge | `2025Ibrahim_EnhancedYOLOv8TSR.pdf` | Hal. 20 & 21 (Tabel 8 & 9) | *"The enhanced model achieves an mAP of 91.5% on GTSRB... runs at 45 FPS"* | **BERTENTANGAN** | **Klaim 98.4% di GTSDB dan 14.2 ms salah.** Naskah asli melaporkan mAP 91.5% pada GTSRB (baseline YOLOv5 87.3%), Precision 93%, Recall 90%, dan kecepatan 45 FPS di Jetson Nano. |
| 13 | **Gao 2025:** Menurunkan salah klasifikasi kritis sebesar 68% dibanding single model | `2025Gao_RobustTSRWeightedVoting.pdf` | Hal. 17 & 20 (Tabel 11 & 22) | *"SL1 misclassifications... 68 (+43)"* | **BERTENTANGAN** | **Klaim "68%" adalah salah kutip dari jumlah absolut.** Angka 68 adalah hitungan jumlah misklasifikasi SL1 pada EfficientNetB0 di bawah FGSM. Reduksi misklasifikasi SL2 di bawah PGD adalah dari 338 ke 48 (reduksi 85.8%). |
| 14 | **Lee 2025 (Adaptive PID):** Tracking RMSE 0.31 km/h, memangkas settling time hingga 35% | `2025Lee_AdaptivePIDLongitudinalTracking.pdf` | Hal. 20 (Gambar 17) | *"Result: RMSE for each evaluation (left—yaw rate error, right—longitudinal velocity)"* | **TIDAK DITEMUKAN** | Angka statis "0.31 km/h", "35%", dan "<1 ms per update" tidak ditemukan di teks paper. Paper menampilkan grafik penurunan RMSE kecepatan longitudinal sepanjang iterasi adaptasi RLS, tanpa klaim waktu eksekusi. |
| 15 | **Vieira 2025:** CLAHE mendongkrak akurasi rambu gelap 4.3% dengan overhead latensi <1.5 ms | `2025Vieira_PreprocessingTSR.pdf` | Hal. 8 (Tabel 2) | *"YUV in particular significantly enhance the performance... improving accuracy from 89.65% to 91.25%"* | **BERTENTANGAN** | **Klaim 4.3% dan <1.5 ms salah.** Di Tabel 2, CLAHE-HOG hanya naik 0.68% (89.65% ke 90.33%). Peningkatan tertinggi diberikan oleh YUV-HOG (naik 1.6% ke 91.25%). |
| 16 | **Lin et al. (YOLO-LLTS) 2025:** Unggul 15.6% mAP dibanding YOLOv8 baseline, kecepatan 68 FPS | `2025Wang_YOLOLLTSTrafficSign.pdf` | Hal. 11 & 12 (Tabel I & IV) | *"YOLO-LLTS achieves state-of-the-art performance... 7.5% mAP50 and 9.8% mAP50:95 on GTSDB-night"* | **SEBAGIAN** | Pada TT100K-Night, YOLO-LLTS mAP50 71.4% vs YOLOv8-L 65.2% (+6.2%) pada 83.3 FPS. Pada GTSDB-Night, mAP50 74.8% vs YOLOv8-L 61.6% (+13.2%) pada 101.0 FPS. Angka "15.6%" dan "68 FPS" tidak akurat. |
| 17 | **Kuros 2022 (QNN):** Mencapai akurasi 96.80% / 95–97% pada GTSRB | `2022Kuros_DeepQuantumNN.pdf` | Hal. 8 (Tabel 1) | *"Table 1... classical network... and quantum convolution... GTSRB dataset"* | **BERTENTANGAN** | Akurasi Quantum Neural Network (QNN) di Tabel 1 adalah antara **92.54% hingga 94.40%** (tertinggi pada batch size 128). Angka 96.80% dan klaim latensi ">500 ms" tidak pernah dilaporkan. |
| 18 | **Farzipour 2023 (LVT):** Mencapai akurasi 99.12% pada GTSRB | `2023Farzipour_LocalVisionTransformer.pdf` | Hal. 1 & 5 (Tabel I & II) | *"Specifically, our proposed final model reached 99.66% accuracy in the German traffic sign"* | **SEBAGIAN** | Model yang diusulkan (*Next-LVT*) mencapai akurasi **99.66%** di GTSRB dan **99.80%** di PTSD (Persian Traffic Sign Dataset, Tabel II). Label "Belgian: 99.8%" adalah keliru dan dikoreksi ke PTSD. |
| 19 | **Lee 2022 (FAUST):** Mencapai 95.8% akurasi pada GTSRB dari model sintetis SYNSIG | `2022Lee_SFUDAUncertaintyTSR.pdf` | Hal. 6 (Tabel 1) | *"Classification accuracy (%) on Digit and Sign... FAUST achieves 95.8"* | **VERIFIED** | Cocok persis dengan naskah. Tabel 1 mencatat $95.80\% \pm 0.2\%$ pada adaptasi SYNSIG $\to$ GTSRB tanpa data sumber. |
| 20 | **De Vos 2023:** Menurunkan jarak speeding pengemudi truk 40–60%, efektif pada batas 60 km/jam | `2023DeVos_ISATruckDriversSimulator.pdf` | Hal. 8 (Tabel 5) & 11 | *"enforced the speed limit of 60 km/h for trucks where a speed sign of 70 km/h was shown"* | **SEBAGIAN** | Persentase jarak speeding di atas limit turun drastis dari 13.4% ke 0.94% ($p < 0.001$). Angka 40–60% adalah parafrase kasar. Paper juga membuktikan perbedaan batas truk (60 km/jam) vs rambu (70 km/jam). |
| 21 | **Al-Hindawi 2024:** CARLA Town04, dry vs rainy, headway policy, mencegah tabrakan | `2024AlHindawi_ACCInCARLASimulator.pdf` | Hal. 1 & 4 | *"In CARLA Town 10, we employ the PID technique with two weather conditions"* | **SEBAGIAN** | Lingkungan uji CARLA adalah **Town 10** (bukan Town04). PID berhasil mencegah tabrakan di kedua cuaca, dengan waktu tempuh bertambah 69.57% saat hujan lebat. |
| 22 | **Komisarenko 2024:** Temperature scaling memangkas ECE $>90\%$ | `2024Komisarenko_FocalLossTemperature.pdf` | Hal. 7 (Tabel 1) | *"Focal temperature scaling outperforms standard temperature scaling"* | **SEBAGIAN** | Angka $>90\%$ berasal dari eksperimen notebook internal proyek kita ($0.0468 \to 0.0047$), bukan paper Komisarenko. Paper Komisarenko meneliti Focal Temperature Scaling pada CIFAR/TinyImageNet. |
| 23 | **Hu 2023 (Survei Sim2Real):** ETS2 fotorealisme tinggi murah, terkendala API sensor & dinamika delay | `2023Hu_SurveySim2RealAutonomousDriving.pdf` | Hal. 12 (Tabel III) | *"Chen et al. [115] \| GTA5/ETS2 \| parallel planning"* | **SEBAGIAN** | Hu et al. hanya menyebut ETS2 dalam satu baris Tabel III merujuk Chen et al. [115] (2019). Pembahasan detail API dan fotorealisme adalah interpretasi sintesis, bukan klaim eksplisit Hu. |
| 24 | **Küppers 2021:** Bayesian Confidence Calibration menurunkan ECE signifikan pada domain otomotif | `2021Kuppers_BayesianConfidenceCalibration.pdf` | Hal. 2 & 5 | *"introduce the detection expected calibration error (D-ECE)"* | **SEBAGIAN** | Küppers mengevaluasi deteksi objek menggunakan metrik *Detection Expected Calibration Error* (D-ECE) pada Cityscapes dan MS COCO (bukan klasifikasi murni CIFAR/ImageNet). |

---

## 4. Bagian C - Audit Repositori Komunitas, Karya Terdekat di Simulator Lain & Kebaruan

### 1. Metodologi Penelusuran Terarah:
Penelusuran dilakukan secara terarah menggunakan Web Search Engine yang mengindeks repositori publik GitHub, server arXiv, dan basis data penerbit ilmiah (MDPI, IEEE Xplore, Springer). Kata "sistematis" dihapus karena penelusuran difokuskan pada kueri terarah tanpa akses API penuh basis data berbayar Scopus/Web of Science.

### 2. Audit Kode & Dokumentasi Repositori Komunitas Terdekat:

| Proyek Komunitas & Tautan | Memakai Model Visi? | Mengenali Rambu Kecepatan Visual? | Membaca Batas Kecepatan dari Telemetri? | Memiliki Fitur ACC? | Bukti Spesifik File / README |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **ETSAuto**<br>([`github.com/Yutong-gannis/ETSAuto`](https://github.com/Yutong-gannis/ETSAuto)) | **YA** | **TIDAK** | **TIDAK** | **TIDAK** | *Kutipan README.md (Fitur & Skenario):* `Adaptive Cruise Control (ACC) \| ✗ \| Not supported`; `Highway \| ✓ \| No longitudinal planning; manual deceleration is required when exiting highways`. Menggunakan ONNXRuntime untuk Lane Centering Control (LCC) dan Forward Collision Warning (FCW); modul TLR/TSR berstatus rencana masa depan. |
| **ETS2LA**<br>([`github.com/ETS2LA/ETS2LA`](https://github.com/ETS2LA/ETS2LA)) | **YA** | **TIDAK** | **YA** | **YA** | Menggunakan model visi untuk deteksi marka jalur (*lane detection*). Mengekstrak batas kecepatan jalan langsung dari plugin telemetri SDK pada field `navigation.speedLimit`. *Kutipan rilis 2026.10.5159:* `Added dedicated Speedlimit Offset settings` (memodifikasi limit navigasi GPS dengan nilai offset statis/persentase); tidak membaca rambu visual. |
| **Europilot**<br>([`github.com/marsauto/europilot`](https://github.com/marsauto/europilot)) | **YA** | **TIDAK** | **TIDAK** | **TIDAK** | Framework Python/Keras untuk kemudi lateral (*steering*) monokular; tidak memiliki kontrol longitudinal, ACC, maupun pengenal rambu. |

### 3. Karya Terdekat di Simulator Lain & Kendaraan Nyata (Tanpa Filter Tahun):
1. **CARLA Autonomous Driving Benchmark (e.g. Codevilla et al. 2019, Prajwal et al. 2022):** Mengintegrasikan detektor rambu visual (YOLO) dengan kontroler longitudinal `VehiclePIDController` di CARLA. *Perbedaan:* CARLA menguji mobil penumpang (sedan) dengan sensor ideal sintetis; proyek kita menguji truk trailer bermuatan di ETS2 dengan dinamika massa berat, transmisi 12-gigi, dan domain gap render visual terhadap dataset nyata GTSRB.
2. **GTA V Autonomous Driving (e.g. DeepDrive, VPilot / Martinez et al. 2017):** Meneliti kemudi lateral end-to-end dan deteksi rintangan di GTA V; tidak meneliti adaptasi batas kecepatan longitudinal berbasis rambu visual GTSRB terkalibrasi.
3. **Sistem Intelligent Speed Adaptation (ISA) Nyata (e.g. Vlassenroot et al. 2007, De Vos et al. 2023):** Bergantung pada peta GPS digital (*geofencing*) atau kamera komersial *black-box* (Mobileye); tidak menyajikan analisis terbuka kalibrasi probabilitas (*temperature scaling*) atau trade-off debouncing terhadap dinamika pengereman.

### 4. Rumusan Kebaruan (Novelty Statement):
> "Berdasarkan penelusuran terarah per **23 Oktober 2026** pada repositori kode publik (GitHub) dan basis data ilmiah (arXiv, IEEE Xplore, MDPI, Springer):
> Karya terdekat di ranah komunitas simulator ETS2 adalah **ETSAuto** yang membangun modul visi LCC/FCW tanpa kendali longitudinal/ACC/rambu, serta **ETS2LA** yang menyediakan kontrol ACC namun mengekstrak batas kecepatan rute langsung dari telemetri GPS tanpa visi komputer.
> Sementara di simulator CARLA dan kendaraan nyata, integrasi TSR closed-loop telah dikaji pada mobil penumpang, namun belum pernah diarahkan pada dinamika truk trailer di ETS2 dengan evaluasi domain gap model GTSRB.
> Dengan demikian, integrasi persepsi rambu visual murni (GTSRB ResNet18 + Temperature Scaling) ke dalam loop kendali longitudinal adaptif tertutup (PID Speed Adaptation) di simulator ETS2 **tidak ditemukan dalam penelusuran**."

---

## 5. Bagian D - Penyelarasan Rubrik Kelayakan Kualitatif (Feasibility)

* **Rubrik Penilaian Kelayakan Teknis (Feasibility):**
  * *Tinggi:* Komponen murni inferensi/statis atau evaluasi offline; SDK/model siap pakai tanpa integrasi kontrol cyber-physical atau pembuatan dataset baru.
  * *Sedang:* Melibatkan integrasi loop tertutup (*closed-loop actuation*), sinkronisasi inter-process communication (IPC) multi-threading, resiko dinamika pengereman/kontroler feedback, atau memerlukan pembuatan/anotasi dataset moderat (100–300 citra).
  * *Rendah:* Memerlukan multi-GPU cluster, pelatihan arsitektur pondasi dari nol, atau manipulasi memory binary simulator tanpa API resmi.

### Penilaian Ulang Komponen & Kandidat Arah:
* **Gap 1 (Perception-Control Decoupling):** Novelty: **Tinggi**, Feasibility: **Sedang** *(dinilai ulang dari Tinggi ke Sedang: integrasi cyber-physical loop tertutup via vgamepad/SDK membawa tantangan timing loop kontrol, jitter latensi multi-proses, dan tuning pengereman fisik)*.
* **Gap 2 (Real-to-Sim Domain Gap di Kabin ETS2):** Novelty: **Sedang–Tinggi**, Feasibility: **Sedang** *(memerlukan perekaman video rute ETS2 dan anotasi manual moderat 100–300 frame rambu)*.
* **Gap 3 (Temporal Debouncing vs Dynamic Braking):** Novelty: **Tinggi**, Feasibility: **Sedang** *(dinilai ulang dari Tinggi ke Sedang: memerlukan pengujian berulang skenario transisi batas kecepatan di simulator dengan sinkronisasi buffer temporal dan dinamika rem truk)*.
* **Gap 4 (Latency Budget on Shared RTX 3050):** Novelty: **Sedang**, Feasibility: **Tinggi** *(Arsitektur ResNet18 FP16 diestimasi ringan, namun beban riil saat berbagi GPU bersama game ETS2 adalah **hipotesis teoretis yang belum diukur secara empiris**)*.
* **Kandidat Arah 1 (Rekomendasi Utama: Closed-Loop Speed Adaptation + Debouncing + Kalibrasi):** Novelty: **Tinggi**, Feasibility: **Sedang** *(menggabungkan seluruh loop tertutup persepsi-kontrol di ETS2, memerlukan sinkronisasi multi-threading dan tuning PID pengereman dinamis)*.

---

## 6. Bagian E - Ground Truth Batas Kecepatan ETS2 & Saluran Resmi SDK

### 1. Status Plugin Komunitas vs SCS SDK Asli:
* Repositori [`RenCloud/scs-sdk-plugin`](https://github.com/RenCloud/scs-sdk-plugin) adalah **plugin komunitas pihak ketiga** (*open-source wrapper*) yang menghubungkan antarmuka C++ SDK resmi dari SCS Software ke shared memory Windows (`Local\SCSTelemetry`).

### 2. Saluran Resmi SCS Telemetry C++ SDK (dari File Header):
Berdasarkan header resmi C++ SCS Software Telemetry SDK:
* **Kecepatan Truk Aktual:**
  * Header: `include/common/scssdk_telemetry_truck_common_channels.h`
  * Nama Konstanta SDK: `SCS_TELEMETRY_TRUCK_CHANNEL_speed` (string channel: `"truck.speed"`)
  * Tipe Data: `float`
  * Satuan: **meter per detik ($\text{m/s}$)** (dikonversi ke km/jam dengan dikalikan $3.6$). Nilai bernilai negatif jika truk bergerak mundur (*reverse*).
* **Batas Kecepatan Rute Navigasi:**
  * Header: `include/common/scssdk_telemetry_truck_common_channels.h` / layout `scs-telemetry-common.hpp`
  * Nama Konstanta SDK: `SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit` / `navigation.speedLimit`
  * Tipe Data: `float`
  * Satuan: **meter per detik ($\text{m/s}$)**. Bernilai $0.0$ pada jalan tanpa batas kecepatan (seperti Autobahn tertentu).

### 3. Status Opsi "Route Advisor Car/Truck" di Game:
* Opsi pergantian batas kecepatan Route Advisor antara "Car" dan "Truck" yang dilaporkan secara informal oleh pemain di forum ditandai sebagai **UNVERIFIED** sampai ditemukan dokumentasi resmi dari SCS Software.

### 4. Batas Statutori Truk Sebagai Parameter Konfigurasi:
* Batas kecepatan truk tidak dijadikan konstanta baku 80 km/jam, melainkan **parameter konfigurasi dinamis** (`TRUCK_SPEED_LIMIT_CONFIG`) dalam sistem ADAS kita:
  $$v_{\text{target}} = \min(v_{\text{detected\_sign}}, v_{\text{truck\_limit\_config}})$$

### 5. Ground Truth Berbasis Anotasi Tingkat Kejadian (Event-Level Annotation):
Untuk mencegah overhead anotasi manual puluhan ribu frame dan mencerminkan sifat fisik perlintasan rambu, ground-truth visual dirancang menggunakan **anotasi tingkat kejadian (*event-level annotation*)**:
* Struktur Log Kejadian Rambu:
  1. `event_id`: ID unik kejadian rambu (misal: `EVT_001`).
  2. `frame_onset`: Nomor frame / timestamp saat rambu pertama kali terlihat jelas di kaca kabin truk.
  3. `frame_passing`: Nomor frame / timestamp saat truk melintasi tiang rambu.
  4. `sign_class`: Kelas rambu visual ground truth (misal: "Speed limit 60").
  5. `sign_speed_limit`: Nilai batas kecepatan rambu ($v_{\text{sign}}$) dalam km/jam.
  6. `road_segment`: Lokasi rute / segmen jalan di ETS2.
* Metrik Evaluasi Terpisah:
  * **Modul Persepsi:**
    * *Event Detection & Recognition Rate (%):* Persentase kejadian rambu yang berhasil dikenali dengan benar sebelum `frame_passing`.
    * *Recognition Horizon (meter / detik):* Jarak atau selang waktu stabilisasi deteksi sebelum tiang rambu, menentukan waktu pengereman aman bagi kontroler.
  * **Modul Kontrol:** Stabilitas tracking terhadap $v_{\text{target}}$ dan deviasi terhadap `telemetry_speed_limit`.

---

## 7. Hal yang Masih Belum Pasti & Perlu Dicek Manual oleh Peneliti (User)

1. **Pengaturan In-Game ETS2:** Periksa menu pengaturan gameplay pada game ETS2 Anda (`Options` $\to$ `Gameplay`) untuk memverifikasi apakah ada opsi resmi terkait tampilan batas kecepatan Route Advisor (Car vs Truck).
2. **Ketersediaan Model Detektor ROI:** Tentukan apakah deteksi kotak rambu pada Fase 5 akan menggunakan YOLOv8n pre-trained (GTSDB/COCO) atau template filtering warna/bentuk OpenCV untuk cropping ROI sebelum diteruskan ke ResNet18 GTSRB.
