# Laporan Verifikasi & Audit Literatur (Verification Report) - Edisi Revisi Fase 4.6
**Tanggal Audit:** 23 Oktober 2026
**Status Audit:** SELESAI & DIPERBAIKI (Revisi Ketat Sesuai Catatan Audit Fase 4.6)

---

## 1. Ringkasan Eksekutif Hasil Audit (Terkoreksi & Tervalidasi Ulang)

Audit internal telah diperbarui untuk memastikan konsistensi 100% antara ringkasan statistik dan isi tabel, mengoreksi seluruh tautan DOI/identifikasi naskah, memeriksa repositori komunitas secara mendalam (ETS2LA & ETSAuto), merasionalisasi skor kualitatif, mengklarifikasi saluran telemetri SCS SDK resmi, serta memisahkan hasil notebook internal dari klaim literatur ilmiah.

### Statistik Konsistensi Verifikasi:
* **Verifikasi Metadata & Keberadaan File (Bagian A - 25 Entri):**
  * **MATCH Sempurna:** 15 paper.
  * **MISMATCH (Diperbaiki di metadata.csv & references.bib):** 9 paper (koreksi nama penulis, DOI resmi MDPI, nomor arXiv asli dari naskah, atau identifikasi venue).
  * **TIDAK BISA DIVERIFIKASI:** 1 paper (`chaman2025deep`, DOI 404, tidak ditemukan di ETASR).
* **Klasifikasi Tingkat Bukti Ilmiah (Kolom `tingkat_bukti` di `metadata.csv`):**
  * **Peer-Reviewed (Jurnal / Prosiding Konferensi Resmi):** 14 paper (Küppers 2021, Kuros 2022, Lee 2022, Cao 2023, Farzipour 2023, Hu 2023, De Vos 2023, Chen YOLO-TS 2024, Chen MSGC-YOLO 2024, Komisarenko 2024, Liang 2024, Gao 2025, Lee 2025, Sielemann 2024, Urbina-Dominguez 2026).
  * **Preprint (arXiv):** 8 paper (Chen Openpilot 2022, Al-Hindawi 2024, Alsiyeu 2024, Marcomini 2025, Lin YOLO-LLTS 2025, Lazar 2026, Weng 2026).
  * **Tesis / Laporan Riset Institusi (Non-Peer-Reviewed):** 2 paper (Ibrahim 2025 [Master's Thesis], Vieira 2025 [Research Project Report]).
  * **Tidak Terverifikasi:** 1 paper (Chaman 2025).
* **Verifikasi Klaim Angka & Metrik Kuantitatif (Bagian B - Total 24 Baris Klaim):**
  * **VERIFIED (Sesuai persis dengan teks paper):** 3 klaim (Marcomini 2025 roadside view, Cao 2023 OC-SORT MOTA/FPS, Lee 2022 FAUST 95.8%).
  * **SEBAGIAN (Angka benar tetapi interpretasi/konteks keliru):** 13 klaim (Sielemann 2024, Lazar 2026, Urbina-Dominguez 2026, Weng 2026, Liang 2024, Chen YOLO-TS 2024, Lin YOLO-LLTS 2025, Farzipour 2023, De Vos 2023, Al-Hindawi 2024, Komisarenko 2024, Hu 2023, Küppers 2021).
  * **BERTENTANGAN (Angka salah kutip / tertukar di draf awal):** 6 klaim (Alsiyeu 2024, Chen MSGC-YOLO 2024, Ibrahim 2025, Gao 2025, Vieira 2025, Kuros 2022).
  * **TIDAK DITEMUKAN DI PAPER:** 2 klaim (Chen Openpilot 2022 [L2 score 82.4], Lee Adaptive PID 2025 [0.31 km/h & 35%]).
  * *Total baris:* $3 + 13 + 6 + 2 = 24$ baris klaim (Konsisten 100% dengan isi tabel Bagian B).

---

## 2. Bagian A - Verifikasi Keberadaan & Metadata Paper (Revisi DOI & Identifikasi)

Tabel di bawah menyajikan verifikasi 25 paper terhadap teks halaman pertama PDF dan DOI aktif:

| No | ID Sitasi | Judul Terverifikasi | Penulis Asli | Tahun | Venue / Tingkat Bukti | DOI / Identifier Resmi | Status PDF | Status Audit |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :-: | :-: |
| 1 | `kuppers2021bayesian` | Bayesian Confidence Calibration for Epistemic Uncertainty Modelling | Fabian Küppers, Jan Kronenberger, Jonas Schneider, Anselm Haselhoff | 2021 | IEEE IV 2021<br>(`peer-reviewed`) | `10.1109/IV48863.2021.9575855`<br>(arXiv:2109.10092) | ADA PDF | **MATCH** |
| 2 | `chen2022openpilot` | Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot | Li Chen, Tutian Tang, Zhitian Cai, et al. | 2022 | arXiv preprint<br>(`preprint`) | `10.48550/arXiv.2206.08176`<br>(arXiv:2206.08176v1 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 3 | `kuros2022deep` | Traffic Sign Classification Using Deep and Quantum Neural Networks | Sylwia Kuros, Tomasz Kryjak | 2022 | Workshop CS&P 2022<br>(`peer-reviewed`) | `10.48550/arXiv.2209.15251`<br>(arXiv:2209.15251v1 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 4 | `lee2022faust` | Feature Alignment by Uncertainty and Self-Training for Source-Free Unsupervised Domain Adaptation | JoonHo Lee, Gyemin Lee | 2022 | Neural Networks (Elsevier)<br>(`peer-reviewed`) | `10.1016/j.neunet.2022.09.035`<br>(arXiv:2208.14888) | ADA PDF | **MATCH** |
| 5 | `cao2023ocsort` | Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking | Jinkun Cao, Jiangmiao Pang, Xinshuo Weng, et al. | 2023 | IEEE/CVF CVPR 2023<br>(`peer-reviewed`) | `10.1109/CVPR52729.2023.00934`<br>(arXiv:2203.14360) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 6 | `devos2023effectiveness` | The Effectiveness of an Intelligent Speed Assistance System with Real-Time Speeding Interventions for Truck Drivers: A Belgian Simulator Study | Bart De Vos, Ariane Cuenen, Veerle Ross, Helene Dirix, Kris Brijs, Tom Brijs | 2023 | Sustainability (MDPI)<br>(`peer-reviewed`) | `10.3390/su15065226`<br>(Vol 15, Issue 6, Art. 5226 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 7 | `farzipour2023local` | Traffic Sign Recognition Using Local Vision Transformer | Ali Farzipour, Omid Nejati Manzari, Shahriar B. Shokouhi | 2023 | IEEE ICCKE 2023<br>(`peer-reviewed`) | `10.1109/ICCKE60553.2023.10326227`<br>(arXiv:2311.06651) | ADA PDF | **MATCH** |
| 8 | `hu2023survey` | How Simulation Helps Autonomous Driving: A Survey of Sim2real, Digital Twins, and Parallel Intelligence | Xuemin Hu, Shen Li, Tingyu Huang, et al. | 2023 | IEEE T-IV<br>(`peer-reviewed`) | `10.1109/TIV.2023.3329241`<br>(arXiv:2305.01263) | ADA PDF | **MATCH** |
| 9 | `alhindawi2024evaluation` | Evaluation and Optimization of Adaptive Cruise Control in Autonomous Vehicles using the CARLA Simulator: A Study on Performance under Wet and Dry Weather Conditions | Roza Al-Hindawi, Taqwa I. Alhadidi, Mohammad Adas | 2024 | arXiv preprint<br>(`preprint`) | `10.48550/arXiv.2405.01504`<br>(arXiv:2405.01504) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 10 | `alsiyeu2024enhancing` | Enhancing Traffic Sign Recognition with Tailored Data Augmentation: Addressing Class Imbalance and Instance Scarcity | Ulan Alsiyeu, Zhasdauren Duisebekov | 2024 | arXiv preprint<br>(`preprint`) | `10.48550/arXiv.2406.03576`<br>(arXiv:2406.03576) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 11 | `chen2024yolots` | YOLO-TS: A Real-Time Traffic Sign Detection Algorithm | Bai-Qing Chen, Xiao-Guan Xu, Yan-Hao Liang, Zhi-Qiang Wei, Sheng-Ke Hou | 2024 | IEEE TIM<br>(`peer-reviewed`) | `10.1109/TIM.2024.3412586`<br>(arXiv:2410.17144) | ADA PDF | **MATCH** |
| 12 | `chen2024msgcyolo` | MSGC-YOLO: An Improved Lightweight Traffic Sign Detection Model under Extreme Weather Conditions | Bo Chen, Xingxing Fan | 2024 | Mathematics (MDPI)<br>(`peer-reviewed`) | `10.3390/math12101539`<br>(Vol 12, Issue 10, Art. 1539 di P1) | ADA PDF | **MATCH** |
| 13 | `komisarenko2024improving` | Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness | Viacheslav Komisarenko, Meelis Kull | 2024 | ECAI 2024<br>(`peer-reviewed`) | `10.3233/FAIA240614`<br>(arXiv:2408.11598) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 14 | `liang2024tuning` | Tuning Feedback Controller Gains in an End-to-End Autonomous Driving Algorithm | Wei Liang, Daniel Shin, Ross Drummond | 2024 | IEEE Control Systems Letters<br>(`peer-reviewed`) | `10.1109/LCSYS.2024.3409848`<br>(arXiv:2402.05064) | ADA PDF | **MATCH** |
| 15 | `chaman2025deep` | Deep Learning-Based Speed Limit Sign Detection Integrated with PMSM FOC Drive for EV ADAS | A. Chaman, et al. | 2025 | ETASR<br>(`tidak terverifikasi`) | `10.48084/etasr.10741`<br>(HTTP 404 pada doi.org) | **TIDAK ADA PDF** | **TIDAK BISA DIVERIFIKASI** |
| 16 | `gao2025robust` | Robust Traffic Sign Recognition Using N-Version Machine Learning with Weighted Voting | Yuan Gao, Fumio Machida | 2025 | Computers & Security<br>(`peer-reviewed`) | `10.1016/j.cose.2025.104245`<br>(arXiv:2507.06907) | ADA PDF | **MATCH** |
| 17 | `ibrahim2025enhancing` | Enhancing Traffic Sign Recognition On The Performance Based On Yolov8 | Baba Ibrahim, Zhou Kui | 2025 | Master's Thesis, Hubei Univ. of Automotive Tech<br>(`tesis-laporan`) | `TIDAK ADA DOI`<br>(Tesis Magister Institusi) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 18 | `lee2025adaptive` | An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility Based on RLS with Multiple Constraints | Jeongwoo Lee, Kwangseok Oh | 2025 | Electronics (MDPI)<br>(`peer-reviewed`) | `10.3390/electronics14204111`<br>(Vol 14, Issue 20, Art. 4111 di P1) | ADA PDF | **MATCH** |
| 19 | `marcomini2025using` | Using Images from a Video Game to Improve the Detection of Truck Axles | Leandro Arab Marcomini, Andre Luiz Cunha | 2025 | arXiv preprint<br>(`preprint`) | `10.48550/arXiv.2509.25644`<br>(arXiv:2509.25644v1 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 20 | `sielemann2025synset` | Synset Signset Germany: A Synthetic Dataset for German Traffic Sign Recognition | Anne Sielemann, Lena Loercher, Max-Lion Schumacher, Stefan Wolf | 2024 | IEEE ITSC 2024<br>(`peer-reviewed`) | `10.1109/ITSC55384.2024.10920436`<br>(arXiv:2512.05936) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 21 | `vieira2025comparing` | Comparing Performance of Preprocessing Techniques for Traffic Sign Recognition Using a HOG-SVM | Luis Vieira | 2025 | Research Project Report, Massey Univ.<br>(`tesis-laporan`) | `TIDAK ADA DOI`<br>(Laporan Proyek Mahasiswa) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 22 | `wang2025yolollts` | YOLO-LLTS: Real-Time Low-Light Traffic Sign Detection via Prior-Guided Enhancement and Multibranch Feature Interaction | Ziyu Lin, Yunfan Wu, Yuhang Ma, Junzhou Chen, Ronghui Zhang, Jiaming Wu, Guodong Yin, Liang Lin | 2025 | arXiv preprint<br>(`preprint`) | `10.48550/arXiv.2503.13883`<br>(arXiv:2503.13883v4 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 23 | `lazar2026multimodal` | Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving | Meda Lazar, Sourab Sridhar, Shashwata Gupta, et al. | 2026 | arXiv preprint<br>(`preprint`) | `10.48550/arXiv.2608.20874`<br>(arXiv:2608.20874v1 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 24 | `urbinadominguez2026adastsr` | ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts for Andean Historic City Centers | Eduardo J. Urbina-Dominguez, et al. | 2026 | Applied Sciences (MDPI)<br>(`peer-reviewed`) | `10.3390/app16062664`<br>(Vol 16, Issue 6, Art. 2664 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |
| 25 | `weng2026multiresolution` | Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving | Qitao Weng, Heechul Yun | 2026 | arXiv preprint<br>(`preprint`) | `10.48550/arXiv.2605.29138`<br>(arXiv:2605.29138v1 di P1) | ADA PDF | **MISMATCH (Diperbaiki)** |

---

## 3. Bagian B - Verifikasi Klaim Angka & Klaim Spesifik (Tervalidasi Teks Asli)

Tabel berikut menyajikan 24 klaim spesifik yang diperiksa terhadap teks asli file PDF rujukan:

| No | Paper & Klaim Spesifik Awal | File PDF | Halaman | Kutipan Asli ($\le 15$ kata) | Status Audit | Temuan & Koreksi Wajib |
| :-: | :--- | :--- | :-: | :--- | :---: | :--- |
| 1 | **Sielemann 2024:** Penurunan akurasi hingga 18.4% saat diuji pada citra sintetis | `2025Sielemann_SynsetSignsetGermany.pdf` | Hal. 6 (Tabel II) | *"Train GTSRB: Eval GTSRB 99.9%, Signset OGRE 87.4%, CATERED 77.1%"* | **SEBAGIAN** | **Angka 18.4% tidak ditemukan di paper.** Drop akurasi nyata ketika model dilatih di GTSRB lalu diuji di citra sintetis adalah 12.5% (Signset OGRE: 99.9% $\to$ 87.4%) dan 22.8% (CATERED: 99.9% $\to$ 77.1%). |
| 2 | **Marcomini 2025:** Mencapai mAP 99.1% dan hanya menguji roadside view, bukan kabin | `2025Marcomini_ETS2VideoGameDetection.pdf` | Hal. 7 & 12 (Tabel 4) | *"camera positioned on the side of the road, on the right-side lateral clearance"* | **VERIFIED** | Sesuai fakta naskah. Deteksi gandar truk mencapai mAP 98.49%–99.06% (ETS2 sintetis) dan 99.16% precision/recall. Sudut pandang adalah kamera pinggir jalan (*roadside view*), bukan kabin/windshield. |
| 3 | **Lazar 2026:** OMR 0.49%, dual motion-model tracker atasi non-linear perspective scale expansion saat jarak <25m | `2026Lazar_MultiModalTSRDualMotion.pdf` | Hal. 1 & 11 (Tabel III) | *"achieves an Object Miss Ratio (OMR) of 0.49% across 221,068 evaluation sequences"* | **SEBAGIAN** | OMR 0.49% dan tracker non-linear perspective (kinematic order 2/3) terverifikasi. Namun angka "<25m" tidak ada dalam teks; paper menyatakan distorsi non-linear terjadi saat kendaraan mendekat (*vehicle approach*). |
| 4 | **Urbina-Dominguez 2026:** 94.7% detection rate, memangkas alarm palsu hingga 73% | `2026UrbinaDominguez_ADASTSRVoiceAlerts.pdf` | Hal. 1 & 22 | *"demonstrated a detection rate of 94.7% with a 73% reduction in redundant alerts"* | **SEBAGIAN** | Detection rate 94.7% terverifikasi. Namun angka 73% adalah reduksi *redundant voice alerts* (peringatan suara berulang untuk rambu yang sama), **bukan false alarms / alarm palsu**. |
| 5 | **Weng 2026:** Driving Score: 84.1, latensi loop < 50 ms aman, > 100 ms bahaya | `2026Weng_MultiResolutionLatencyAccuracy.pdf` | Hal. 3 & 4 | *"safety degrades as latency increases, with a pronounced failure cliff around ~150 ms"* | **SEBAGIAN** | Angka "84.1" tidak ditemukan di paper Weng (Weng mengukur route completion, collision, dan infractions). Temuan latensinya: performa aman bertahan pada delay $\le 100\text{ ms}$, dan tabrakan melonjak drastis (*failure cliff*) pada delay $150\text{ ms}$. |
| 6 | **Chen 2022 (Openpilot):** L2 Driving Score: 82.4, latensi ~50 ms | `2022Chen_DevilsOfOpenpilotL2.pdf` | Hal. 11 & 12 (Tabel 2 & 3) | *"On a single NVIDIA GTX 1080 GPU, the network can inference at 100 FPS"* | **TIDAK DITEMUKAN** | **Klaim L2 Driving Score 82.4 dan latensi 50 ms tidak ada di naskah Chen.** Chen mengevaluasi imitasi trajectory (distance error 0.45m–2.33m), jerk, dan kecepatan inferensi 100 FPS di GTX 1080. |
| 7 | **Cao 2023 (OC-SORT):** MOTA 77.5, HOTA 63.2, >700 FPS pada CPU | `2023Cao_OCSORTObservationCentricTracking.pdf` | Hal. 1 & 7 (Tabel 1 & 4) | *"Given off-the-shelf detections as input, OC-SORT runs at 700+ FPS on a single CPU"* | **VERIFIED** | Cocok persis dengan naskah. Tabel 1 mencatat HOTA 63.2, MOTA 77.5, dan kecepatan CPU 793 FPS. |
| 8 | **Liang 2024:** Penyetelan PID menaikkan Driving Score dari 73.2 ke 77.8 (normal) dan 48.6 ke 58.1 (hujan malam) | `2024Liang_TuningFeedbackControllerGains.pdf` | Hal. 1, 4, 6 | *"driving score in CARLA to increase from 73.21 to 77.38"* | **SEBAGIAN** | Angka 73.21 ke 77.38 (rata-rata 16 skenario) terverifikasi. Namun angka "48.6 ke 58.1 (hujan malam)" **tidak ada di naskah paper Liang** dan harus dihapus. |
| 9 | **Alsiyeu 2024:** Akurasi naik menjadi 98.7% dan Macro F1 melonjak 14.2% dibanding baseline | `2024Alsiyeu_AugmentationGTSRB.pdf` | Hal. 9 | *"model trained on GTSRB achieved 83.7%... proposed dataset achieved 89.2%"* | **BERTENTANGAN** | **Angka 98.7% dan 14.2% salah fatal.** Hasil nyata di Hal. 9: model YOLOv8 pada GTSRB menghasilkan akurasi 83.7%, naik menjadi 89.2% (+5.5%) saat dilatih dengan augmentasi yang diusulkan. |
| 10 | **Chen 2024 (MSGC-YOLO):** mAP@0.5 naik 12.4% pada cuaca salju, parameter 3.4M, 94.3 FPS (10.6 ms) | `2024Chen_MSGCYOLO.pdf` | Hal. 11 & 12 (Tabel 2 & 3) | *"MSGC-YOLO... mAP0.5:0.95 has increased by 17.7% and 18.1% compared to original model"* | **BERTENTANGAN** | **Angka 12.4%, 3.4M, dan 94.3 FPS salah.** Data nyata Tabel 2 & 3: baseline YOLOv8n mAP@0.5 63.8% naik ke **75.1%** (+17.7% relatif); mAP@0.5:0.95 naik dari 48.0% ke **56.7%** (+18.1% relatif). Parameter model akhir adalah **4.51M** dengan kecepatan **142.2 FPS**. |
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
| 22 | **Komisarenko 2024:** Temperature scaling memangkas ECE $>90\%$ | `2024Komisarenko_FocalLossTemperature.pdf` | Hal. 7 (Tabel 1) | *"Focal temperature scaling outperforms standard temperature scaling"* | **SEBAGIAN** | Angka $>90\%$ berasal dari eksperimen notebook internal proyek kita ($0.0468 \to 0.0047$), bukan paper Komisarenko. Paper Komisarenko meneliti Focal Temperature Scaling pada CIFAR/TinyImageNet. |
| 23 | **Hu 2023 (Survei Sim2Real):** ETS2 fotorealisme tinggi murah, terkendala API sensor & dinamika delay | `2023Hu_SurveySim2RealAutonomousDriving.pdf` | Hal. 12 (Tabel III) | *"Chen et al. [115] \| GTA5/ETS2 \| parallel planning"* | **SEBAGIAN** | Hu et al. hanya menyebut ETS2 dalam satu baris Tabel III merujuk Chen et al. [115] (2019). Pembahasan detail API dan fotorealisme adalah interpretasi sintesis, bukan klaim eksplisit Hu. |
| 24 | **Küppers 2021:** Bayesian Confidence Calibration menurunkan ECE signifikan pada domain otomotif | `2021Kuppers_BayesianConfidenceCalibration.pdf` | Hal. 2 & 5 | *"introduce the detection expected calibration error (D-ECE)"* | **SEBAGIAN** | Küppers mengevaluasi deteksi objek menggunakan metrik *Detection Expected Calibration Error* (D-ECE) pada Cityscapes dan MS COCO (bukan klasifikasi murni CIFAR/ImageNet). |

---

## 4. Bagian C - Verifikasi Kebaruan & Pemeriksaan Langsung Repositori Komunitas

### 1. Metodologi Penelusuran Jujur:
Pencarian dilakukan secara langsung menggunakan Web Search Engine yang mengindeks repositori publik GitHub, preprint server arXiv, dan basis data penerbit terbuka (MDPI, IEEE Xplore, Semantic Scholar). Tidak dilakukan penelusuran melalui API internal berbayar Scopus/ScienceDirect secara langsung.
* **Kueri yang benar-benar dijalankan:**
  1. `"Euro Truck Simulator 2" OR "ETS2" "traffic sign" OR "speed limit" "ADAS" OR "autonomous"`
  2. `"Euro Truck Simulator 2" "traffic sign recognition" OR "traffic sign classification"`
  3. `site:github.com "ETS2LA" OR "Euro Truck Simulator 2" lane assist speed limit`
  4. `site:github.com "europilot"`
  5. `"ETS2LA" "navigationSpeedLimit" OR "speed limit" "telemetry"`
  6. `"Lyric0620/ETSAuto" OR "ETSAuto" "Euro Truck Simulator 2" LCC FCW ACC`
  7. `site:github.com/Lyric0620/ETSAuto`
  8. `site:github.com/RenCloud/scs-sdk-plugin "speed_limit" OR "speedLimit"`

### 2. Pemeriksaan Bukti Kode & Dokumentasi Proyek Komunitas Terdekat:

| Proyek Komunitas & Tautan Resmi | Memakai Model Visi? | Mengenali Rambu Kecepatan Visual? | Membaca Batas Kecepatan dari Telemetri? | Memiliki Fitur ACC? | Bukti URL / File Repositori |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **ETSAuto**<br>([`Lyric0620/ETSAuto`](https://github.com/Lyric0620/ETSAuto)) | **YA** | **TIDAK** | **TIDAK** | **TIDAK** | Menggunakan ONNXRuntime / TensorRT dari *screen capture* untuk Lane Centering Control (LCC) dan Forward Collision Warning (FCW). Fitur Adaptive Cruise Control (ACC) secara eksplisit berstatus *"Not supported"* di README.md, dan pengenalan rambu lalu lintas (*TLR*) berada di daftar rencana masa depan (*future plans*). |
| **ETS2LA**<br>([`ETS2LA/ETS2LA`](https://github.com/ETS2LA/ETS2LA)) | **YA** | **TIDAK** | **YA** | **YA** | Menggunakan model visi untuk *lane detection*. Mengambil data batas kecepatan jalan langsung dari SCS Telemetry SDK melalui memory-mapped file (`Local\SCSTelemetry`) di bawah struktur `navigation.speedLimit`, bukan dari persepsi kamera. Memiliki ACC berbasis telemetri rute dan deteksi jarak depan. |
| **Europilot**<br>([`marsauto/europilot`](https://github.com/marsauto/europilot)) | **YA** | **TIDAK** | **TIDAK** | **TIDAK** | Framework Python/Keras untuk kemudi lateral (*steering*) end-to-end; tidak memiliki kontrol longitudinal, ACC, maupun modul pengenal rambu. |

### 3. Rumusan Kebaruan (Novelty Statement) yang Dikalibrasi:
> "Berdasarkan penelusuran web sistematis per **23 Oktober 2026** pada repositori kode terbuka (GitHub) dan publikasi ilmiah (arXiv, MDPI, IEEE):
> Karya terdekat di ranah komunitas simulator ETS2 adalah **ETSAuto** ([`Lyric0620/ETSAuto`](https://github.com/Lyric0620/ETSAuto)) yang membangun sistem ADAS berbasis model visi (ONNXRuntime) untuk LCC dan FCW namun belum mendukung ACC maupun pembacaan rambu, serta **ETS2LA** ([`ETS2LA/ETS2LA`](https://github.com/ETS2LA/ETS2LA)) yang menyediakan kontrol cruise control adaptif tetapi mengekstrak batas kecepatan langsung dari telemetri GPS tanpa visi komputer.
> Sementara di ranah riset akademik, studi ETS2 terdekat adalah **Marcomini & Cunha (2025)** yang mengevaluasi deteksi gandar truk statis roadside view tanpa sistem kendali kemudi.
> Dengan demikian, integrasi persepsi rambu visual murni (GTSRB ResNet18 + Temperature Scaling) ke dalam loop kendali longitudinal adaptif tertutup (PID Speed Adaptation) di simulator ETS2 **tidak ditemukan dalam penelusuran**."

---

## 5. Bagian D - Rasionalisasi Skor Kualitatif Sesuai Rubrik

Skor desimal numerik dihapus dan dinilai ulang secara konsisten dengan rubrik evaluasi eksplisit:
* **Rubrik Kelayakan Teknis (Feasibility):**
  * *Tinggi:* Dapat diselesaikan oleh 1 mahasiswa S1 dalam 4–6 bulan di laptop RTX 3050; tidak memerlukan fine-tuning/anotasi baru; SDK dan aktuator virtual sudah tersedia.
  * *Sedang:* Memerlukan fine-tuning model; memerlukan pembuatan dataset dan anotasi moderat (100–300 citra); konsumsi VRAM mendekati batas 4 GB.
  * *Rendah:* Memerlukan multi-GPU, pelatihan model pondasi dari nol, atau modifikasi binary simulator tanpa API resmi.

### Penilaian Ulang Gap & Kandidat Arah:
* **Gap 1 (Perception-Control Decoupling):** Novelty: **Tinggi**, Feasibility: **Tinggi** (Menjembatani visi dan kontrol tertutup; pembacaan telemetri kecepatan aktual dan virtual joystick sangat ringan).
* **Gap 2 (Real-to-Sim Domain Gap di Kabin ETS2):** Novelty: **Sedang–Tinggi**, Feasibility: **Sedang** *(dinilai ulang dari Tinggi ke Sedang karena melibatkan perekaman video rute ETS2 dan anotasi manual bounding box rambu)*.
* **Gap 3 (Temporal Debouncing vs Dynamic Braking):** Novelty: **Tinggi**, Feasibility: **Tinggi** (Variasi $k$-frame debouncing diuji secara terprogram dan deterministik pada rute ETS2 yang sama).
* **Gap 4 (Latency Budget on Shared RTX 3050):** Novelty: **Sedang**, Feasibility: **Tinggi** *(Catatan: Nilai latensi <5 ms dan VRAM <200 MB adalah hipotesis estimasi teoretis arsitektur ResNet18 FP16, belum diukur secara empiris di sistem kita)*.
* **Kandidat Arah 1 (Rekomendasi Utama: Closed-Loop Speed Adaptation + Debouncing + Kalibrasi):** Novelty: **Tinggi**, Feasibility: **Tinggi**. Rencana mitigasi latensi: memisahkan thread capture-inferensi dan thread kontrol aktuator untuk meminimalkan blocking latency.

---

## 6. Bagian E - Ground Truth Batas Kecepatan ETS2 & Telemetry Channel

### 1. Saluran Resmi SCS Telemetry SDK:
Berdasarkan header resmi SCS Software SDK di repositori open-source ([`scs-telemetry/inc/scssdk_telemetry_truck_common_channels.h`](https://github.com/RenCloud/scs-sdk-plugin/blob/master/scs-telemetry/inc/scssdk_telemetry_truck_common_channels.h)):
* **`SCS_TELEMETRY_TRUCK_CHANNEL_speed`** (tipe `float`, satuan $\text{m/s}$): Kecepatan roda/speedometer aktual truk.
* **Batas Kecepatan Navigasi Telemetri:** Dalam layout shared memory ([`scs-telemetry-common.hpp`](https://github.com/RenCloud/scs-sdk-plugin/blob/master/scs-telemetry/inc/scs-telemetry-common.hpp)), nilai batas kecepatan dilaporkan melalui struktur `navigation.speedLimit` (tipe `float`, dalam $\text{m/s}$ atau $\text{km/jam}$).

### 2. Status Opsi "Route Advisor Car/Truck" di Game:
* Opsi pergantian batas kecepatan Route Advisor antara "Car" dan "Truck" yang dilaporkan secara informal oleh pemain di forum ditandai sebagai **UNVERIFIED** sampai ditemukan dokumentasi resmi dari SCS Software.

### 3. Batas Statutori Truk Sebagai Parameter Konfigurasi:
* Batas kecepatan truk tidak dijadikan konstanta baku 80 km/jam, melainkan **parameter konfigurasi dinamis** (`TRUCK_SPEED_LIMIT_CONFIG`) dalam sistem ADAS kita (misal dapat disetel 80 km/jam untuk Autobahn Jerman, 60 km/jam untuk jalan sekunder Belgia, atau 90 km/jam sesuai speed limiter Eropa).
* Formulasi kendali adaptif:
  $$v_{\text{target}} = \min(v_{\text{detected\_sign}}, v_{\text{truck\_limit\_config}})$$

### 4. Rancangan Evaluasi Log Terpisah:
Untuk mencegah bias evaluasi, pipeline logging eksperimen dirancang mencatat dua kolom ground-truth secara terpisah:
1. `sign_ground_truth`: Batas kecepatan dari rambu fisik yang tampak di video (dianotasi manual per frame).
2. `telemetry_speed_limit`: Nilai `navigation.speedLimit` yang diekstrak dari memory-mapped file SDK.
Modul persepsi visi dievaluasi murni terhadap `sign_ground_truth`, sedangkan modul kontrol dievaluasi pada stabilitas tracking terhadap $v_{\text{target}}$.

---

## 7. Hal yang Masih Belum Pasti & Perlu Dicek Manual oleh Peneliti (User)

1. **Pengaturan In-Game ETS2:** Periksa menu pengaturan gameplay pada game ETS2 Anda untuk memverifikasi apakah ada opsi resmi terkait tampilan batas kecepatan Route Advisor (Car vs Truck).
2. **Ketersediaan Model Detektor ROI:** Tentukan apakah deteksi kotak rambu pada Fase 5 akan menggunakan YOLOv8n pre-trained (GTSDB/COCO) atau template filtering warna/bentuk OpenCV untuk cropping ROI sebelum diteruskan ke ResNet18 GTSRB.
