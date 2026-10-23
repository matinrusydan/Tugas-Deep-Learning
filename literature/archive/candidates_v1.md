# Daftar Kandidat Literatur Riset ADAS Berbasis Simulator (ETS2 + GTSRB)

Dokumen ini memuat daftar 25 paper ilmiah terverifikasi (2016–2026, mayoritas 2019+) yang relevan langsung dengan perancangan sistem ADAS simulator-in-the-loop (Speed Limit Adaptation berbasis deteksi rambu jalan dan kontrol longitudinal pada Euro Truck Simulator 2).

Setiap entri telah diverifikasi langsung terhadap catatan publikasi resminya (arXiv, CVF, IEEE, MDPI, ETASR).

---

## Ringkasan Distribusi Klaster

| Kode | Klaster Topik | Jumlah Paper | Cakupan Inti |
| :---: | :--- | :---: | :--- |
| **A** | Traffic Sign Recognition (Klasifikasi & Kalibrasi) | 5 | GTSRB, ResNet, focal loss, ECE, temperature scaling |
| **B** | Traffic Sign Detection (Deteksi Ringan Real-Time) | 4 | TT100K, MTSD, YOLOv8/YOLO-TS, deteksi objek kecil pada GPU terbatas |
| **C** | Domain Gap, Synthetic Data & Sim-to-Real | 4 | Synset/GTSRB gap, self-ensembling UDA, Sim2Real survey, ETS2 synthetic data |
| **D** | Speed Limit Assist & Intelligent Speed Adaptation (ISA) | 3 | ISA berbasis visual, regulasi kecepatan tertutup, integrasi ADAS rambu |
| **E** | Game & Simulator-in-the-Loop Autonomous Driving | 4 | CARLA benchmark, GTA V visual extraction, CIL, Openpilot L2 single-device |
| **F** | Temporal Filtering, Tracking & Debouncing | 2 | Dual motion-model Kalman filter, rule-based temporal persistence, voting video |
| **G** | Kontrol Longitudinal (PID/ACC) & Latensi End-to-End | 3 | Kontrol kecepatan PID di CARLA, trade-off akurasi-latensi, adaptive PID latency |
| **Total** | | **25** | Seluruhnya Open Access terverifikasi |

---

## Daftar Lengkap Kandidat Paper

### Klaster A: Traffic Sign Recognition (Klasifikasi, CNN/ResNet, & Kalibrasi)

#### 1. On Calibration of Modern Neural Networks
* **Penulis:** Chuan Guo, Geoff Pleiss, Yu Sun, Kilian Q. Weinberger
* **Tahun:** 2017
* **Venue:** International Conference on Machine Learning (ICML 2017)
* **DOI / URL:** [arXiv:1706.04599](https://arxiv.org/abs/1706.04599) | [PMLR Link](http://proceedings.mlr.press/v70/guo17a.html)
* **Klaster:** A
* **Alasan Relevan:** Dasar teoretis dan matematis dari metode **Temperature Scaling** dan metrik **ECE (Expected Calibration Error)** yang telah diimplementasikan pada model ResNet18 di proyek ini. Sangat penting untuk menetapkan *confidence threshold* deteksi rambu yang tidak *overconfident* sebelum mengirim target batas kecepatan ke sistem kontrol.

#### 2. Enhancing Traffic Sign Recognition with Tailored Data Augmentation
* **Penulis:** U. Alsiyeu, Z. Duisebekov
* **Tahun:** 2024
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2406.03576](https://arxiv.org/abs/2406.03576)
* **Klaster:** A (dan C)
* **Alasan Relevan:** Meneliti augmentasi data yang dirancang khusus untuk mengatasi ketidakseimbangan kelas (*class imbalance*) ekstrem pada dataset GTSRB 43 kelas, langsung selaras dengan eksperimen augmentasi dan weighted sampling pada notebook proyek.

#### 3. Improving Calibration by Relating Focal Loss, Temperature Scaling
* **Penulis:** Vladyslav Komisarenko, Meelis Kull
* **Tahun:** 2024
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2408.11598](https://arxiv.org/abs/2408.11598)
* **Klaster:** A
* **Alasan Relevan:** Menganalisis interaksi langsung antara optimasi Focal Loss (penanganan data tak seimbang) dengan Temperature Scaling pasca-latih, memberikan landasan teoritis bagi kalibrasi model yang dilatih dengan loss termodifikasi.

#### 4. Bayesian Confidence Calibration for Epistemic Uncertainty Modelling
* **Penulis:** Fabian Küppers, Jan Schneider, Jonas Haselhoff
* **Tahun:** 2021
* **Venue:** IEEE Intelligent Vehicles Symposium (IV 2021)
* **DOI / URL:** [arXiv:2109.10092](https://arxiv.org/abs/2109.10092) | [IEEE Xplore](https://doi.org/10.1109/IV48863.2021.9575855)
* **Klaster:** A
* **Alasan Relevan:** Membahas kalibrasi probabilitas dan pemodelan ketidakpastian (*epistemic uncertainty*) khusus untuk modul persepsi visual pada sistem otomotif/kemudi otonom demi mencegah keputusan salah berisiko tinggi.

#### 5. Traffic Sign Recognition Using Local Vision Transformer
* **Penulis:** Ali Farzipour, Omid Nejati Manzari, Shahriar B. Shokouhi
* **Tahun:** 2023
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2311.06651](https://arxiv.org/abs/2311.06651)
* **Klaster:** A
* **Alasan Relevan:** Membandingkan arsitektur Vision Transformer berfokus lokal dengan konvolusional standar (CNN/ResNet) pada benchmark GTSRB, menjadi rujukan evaluasi kapasitas model klasifikasi pada objek rambu kecil.

---

### Klaster B: Traffic Sign Detection (Deteksi Ringan, Real-Time di GPU Terbatas)

#### 6. The Mapillary Traffic Sign Dataset for Detection and Classification on a Global Scale
* **Penulis:** Christian Ertler, Jerneja Mislej, Tobias Ollmann, Lorenzo Porzi, Gerhard Neuhold, Yubin Kuang
* **Tahun:** 2020
* **Venue:** European Conference on Computer Vision (ECCV 2020)
* **DOI / URL:** [arXiv:1909.04422](https://arxiv.org/abs/1909.04422) | [Springer Link](https://doi.org/10.1007/978-3-030-58542-6_5)
* **Klaster:** B
* **Alasan Relevan:** Dataset patokan dunia nyata global (MTSD, 100k citra, 300+ kelas rambu) untuk melatih atau mengevaluasi model detektor rambu utuh sebelum dipotong ke classifier. Menjadi rujukan standar variasi ukuran bounding box rambu di jalan.

#### 7. Traffic-Sign Detection and Classification in the Wild
* **Penulis:** Zhe Zhu, Dun Liang, Songhai Zhang, Xiaolei Huang
* **Tahun:** 2016
* **Venue:** IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2016)
* **DOI / URL:** [CVF Open Access](https://openaccess.thecvf.com/content_cvpr_2016/papers/Zhu_Traffic-Sign_Detection_and_CVPR_2016_paper.pdf) | [DOI: 10.1109/CVPR.2016.232](https://doi.org/10.1109/CVPR.2016.232)
* **Klaster:** B
* **Alasan Relevan:** Memperkenalkan benchmark Tsinghua-Tencent 100K (TT100K) dan merumuskan tantangan esensial pendeteksian rambu kecil (*extreme small-scale objects*) pada citra jalan raya beresolusi tinggi, situasi yang sama persis saat screen capture game 1080p.

#### 8. Enhancing Traffic Sign Recognition On The Performance Based On Yolov8
* **Penulis:** Baba Ibrahim, Zhou Kui
* **Tahun:** 2025
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2504.02884](https://arxiv.org/abs/2504.02884)
* **Klaster:** B
* **Alasan Relevan:** Mengoptimalkan YOLOv8 dengan Coordinate Attention (CA) dan BiFPN untuk inferensi perangkat edge real-time dengan evaluasi langsung pada GTSRB, GTSDB, dan TT100K. Sangat aplikatif untuk detektor tahap 1 yang ringan di GPU RTX 3050 Laptop.

#### 9. YOLO-TS: Real-Time Traffic Sign Detection with Enhanced Accuracy Using Optimized Receptive Fields and Anchor-Free Fusion
* **Penulis:** Junzhou Chen, Heqiang Huang, Ronghui Zhang, Nengchao Lyu, Yanyong Guo, Hong-Ning Dai, Hong Yan
* **Tahun:** 2024
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2410.17144](https://arxiv.org/abs/2410.17144)
* **Klaster:** B
* **Alasan Relevan:** Merancang arsitektur deteksi rambu jalan berbasis anchor-free dengan receptive field adaptif untuk menangkap rambu jalan berukuran mikro di layar secara cepat dan berlatensi rendah.

---

### Klaster C: Domain Gap, Synthetic Data & Sim-to-Real

#### 10. Synset Signset Germany: a Synthetic Dataset for German Traffic Sign Recognition
* **Penulis:** Alexander Sielemann, et al.
* **Tahun:** 2025
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2512.05936](https://arxiv.org/abs/2512.05936)
* **Klaster:** C
* **Alasan Relevan:** Membangun kembaran sintetis (*synthetic twin*) untuk 43 kelas rambu GTSRB menggunakan pemodelan analitik pencahayaan dan tekstur sintetis, memberikan wawasan analitis kunci tentang bagaimana fitur visual model GTSRB bereaksi terhadap citra ter-render sintetis (seperti halnya grafis ETS2).

#### 11. Self-ensembling for visual domain adaptation
* **Penulis:** Geoffrey French, Michal Mackiewicz, Mark Fisher
* **Tahun:** 2018
* **Venue:** International Conference on Learning Representations (ICLR 2018)
* **DOI / URL:** [arXiv:1706.05208](https://arxiv.org/abs/1706.05208) | [OpenReview](https://openreview.net/forum?id=rkpoTaxA-)
* **Klaster:** C
* **Alasan Relevan:** Paper patokan unsupervised domain adaptation (UDA) yang secara eksplisit menggunakan transfer sintetis-ke-nyata (Syn-Signs $\to$ GTSRB) via Mean Teacher dan konsistensi noise, relevan untuk bridging representasi fitur antara GTSRB dan ETS2.

#### 12. How Simulation Helps Autonomous Driving: A Survey of Sim2real, Digital Twins, and Parallel Intelligence
* **Penulis:** Xuemin Hu, Shen Li, Tingyu Huang, Bo Tang, Rouxing Huai, Long Chen
* **Tahun:** 2023
* **Venue:** IEEE Transactions on Intelligent Vehicles (T-IV)
* **DOI / URL:** [arXiv:2305.01263](https://arxiv.org/abs/2305.01263) | [IEEE Xplore](https://doi.org/10.1109/TIV.2023.3283287)
* **Klaster:** C (dan E)
* **Alasan Relevan:** Tinjauan sistematis mutakhir tentang fenomena *Reality Gap (RG)*, metode mitigasi kesenjangan domain persepsi simulator-ke-dunia nyata, serta pemanfaatan simulator 3D virtual dalam pengembangan sistem kemudi otonom tertutup.

#### 13. Using Images from a Video Game to Improve the Detection of Truck Axles
* **Penulis:** Leandro A. Marcomini, André L. Cunha
* **Tahun:** 2025
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2509.25644](https://arxiv.org/abs/2509.25644)
* **Klaster:** C (dan E)
* **Alasan Relevan:** Studi empiris yang secara eksplisit mengekstraksi citra dan aset visual dari game **Euro Truck Simulator 2 (ETS2)** untuk melatih model deteksi objek CNN/YOLO, membuktikan viabilitas dan karakteristik transfer representasi game ETS2 ke pipeline visi komputer.

---

### Klaster D: Speed Limit Assist & Intelligent Speed Adaptation (ISA)

#### 14. $\text{ISA}^2$: Intelligent Speed Adaptation from Appearance
* **Penulis:** Carlos Herranz-Perdiguero, Roberto J. López-Sastre
* **Tahun:** 2018
* **Venue:** IROS 2018 Workshop (PPNIV'18)
* **DOI / URL:** [arXiv:1810.05016](https://arxiv.org/abs/1810.05016)
* **Klaster:** D
* **Alasan Relevan:** Merumuskan paradigma penurunan target kecepatan yang legal dan aman secara langsung dari tampilan visual jalan raya (*appearance-based speed recommendation*), selaras dengan logika pemetaan persepsi rambu batas kecepatan ke state kecepatan kendaraan.

#### 15. Deep Learning-Based Speed Limit Sign Detection Using YOLOv11 Applied to Speed Regulation in Electric Vehicles for ADAS
* **Penulis:** Mohammed Chaman, et al.
* **Tahun:** 2025
* **Venue:** Engineering, Technology & Applied Science Research (ETASR), Vol. 15, No. 4, pp. 25354–25362
* **DOI / URL:** [DOI: 10.48084/etasr.10741](https://doi.org/10.48084/etasr.10741)
* **Klaster:** D (dan G)
* **Alasan Relevan:** Contoh implementasi ADAS nyata yang mengintegrasikan deteksi rambu batas kecepatan secara real-time langsung ke modul kontrol regulasi kecepatan motor kendaraan secara tertutup (*closed-loop*).

#### 16. ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts for Andean Historic City Centers
* **Penulis:** Eduardo J. Urbina-Dominguez, Hemerson Lizarbe-Alarcon, Yuri Galvez-Gastelu, Efrain E. Porras-Flores, Wilmer E. Moncada-Sosa, Jose E. Estrada-Cardenas, Tenorio Omar
* **Tahun:** 2026
* **Venue:** Applied Sciences (MDPI), Vol. 16, Issue 6, Art. 2664
* **DOI / URL:** [DOI: 10.3390/app16062664](https://doi.org/10.3390/app16062664)
* **Klaster:** D (dan F)
* **Alasan Relevan:** Sistem ADAS TSR berbasis video lengkap yang memadukan deteksi rambu, klasifikasi keyakinan tinggi, filtering temporal berbasis aturan (*rule-based debouncing*), dan pemicuan notifikasi suara kabin.

---

### Klaster E: Game & Simulator-in-the-Loop Autonomous Driving

#### 17. CARLA: An Open Urban Driving Simulator
* **Penulis:** Alexey Dosovitskiy, German Ros, Felipe Codevilla, Antonio Lopez, Vladlen Koltun
* **Tahun:** 2017
* **Venue:** Conference on Robot Learning (CoRL 2017, PMLR Vol. 78)
* **DOI / URL:** [arXiv:1711.03938](https://arxiv.org/abs/1711.03938) | [PMLR Link](https://proceedings.mlr.press/v78/dosovitskiy17a.html)
* **Klaster:** E
* **Alasan Relevan:** Paper patokan evaluasi sistem otonom otonomi penuh (klasik modular vs end-to-end) pada platform simulator interaktif 3D, menjadi rujukan metodologis evaluasi simulator-in-the-loop tertutup.

#### 18. Playing for Data: Ground Truth from Computer Games
* **Penulis:** Stephan R. Richter, Vibhav Vineet, Stefan Roth, Vladlen Koltun
* **Tahun:** 2016
* **Venue:** European Conference on Computer Vision (ECCV 2016)
* **DOI / URL:** [arXiv:1608.02192](https://arxiv.org/abs/1608.02192) | [Springer Link](https://doi.org/10.1007/978-3-319-46475-6_7)
* **Klaster:** E (dan C)
* **Alasan Relevan:** Karya fundamental dalam menjembatani game komersial 3D fotorealistik (GTA V) dengan visi komputer melalui intercept render buffer dan interaksi simulator, menjadi inspirasi arsitektur screen capture ETS2.

#### 19. End-to-End Driving via Conditional Imitation Learning
* **Penulis:** Felipe Codevilla, Matthias Müller, Alexey Dosovitskiy, Antonio López, Vladlen Koltun
* **Tahun:** 2018
* **Venue:** IEEE International Conference on Robotics and Automation (ICRA 2018)
* **DOI / URL:** [arXiv:1710.02410](https://arxiv.org/abs/1710.02410) | [IEEE Xplore](https://doi.org/10.1109/ICRA.2018.8460487)
* **Klaster:** E
* **Alasan Relevan:** Menunjukkan arsitektur pengemudian terarah di simulator di mana modul kontrol bereaksi terhadap kondisi perintah navigasi diskrit tingkat tinggi (seperti halnya perubahan batas kecepatan target aktif).

#### 20. Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot
* **Penulis:** Li Chen, Tutian Tang, Zhitian Cai, Yang Li, Penghao Wu, Hongyang Li, Jianping Shi, Junchi Yan, Yu Qiao
* **Tahun:** 2022
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2206.08176](https://arxiv.org/abs/2206.08176)
* **Klaster:** E (dan D)
* **Alasan Relevan:** Membedah arsitektur perangkat lunak sistem ADAS Level 2 open-source paling populer (Openpilot) yang beroperasi secara real-time pada satu perangkat komputasi hemat daya dengan kamera monokular, memberi preseden praktis bagi desain loop ADAS simulator-in-the-loop eksternal.

---

### Klaster F: Temporal Filtering, Tracking & Debouncing

#### 21. Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving
* **Penulis:** Meda Lazar, Sourab Sridhar, Shashwata Gupta, Alexandra Tripcea, Varun Ravi, Senthil Yogamani
* **Tahun:** 2026
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2608.20874](https://arxiv.org/abs/2608.20874)
* **Klaster:** F
* **Alasan Relevan:** Menemukan bahwa rambu lalu lintas mengalami dinamika skala dan posisi non-linear dramatis pada bidang citra 2D saat didekati kendaraan, sehingga filter tracking linier standar gagal. Mengusulkan *dual motion-model tracker* untuk menjaga stabilitas tracking rambu di video.

#### 22. An Incremental Framework for Video-Based Traffic Sign Detection, Tracking, and Recognition
* **Penulis:** Yuan Yuan, Zhetuo Xiong, Qi Wang
* **Tahun:** 2017
* **Venue:** IEEE Transactions on Intelligent Transportation Systems (T-ITS), Vol. 18, No. 7, pp. 1918–1929
* **DOI / URL:** [DOI: 10.1109/TITS.2016.2614548](https://doi.org/10.1109/TITS.2016.2614548)
* **Klaster:** F
* **Alasan Relevan:** Memperkenalkan arsitektur bertahap (incremental) untuk deteksi, pelacakan asosiasi temporal, dan fusi multi-frame untuk menstabilkan prediksi rambu pada streaming video kendaraan yang bergerak, mencegah *flickering* atau salah prediksi sesaat.

---

### Klaster G: Kontrol Longitudinal (PID/ACC) & Latensi End-to-End

#### 23. Evaluation and Optimization of Adaptive Cruise Control in Autonomous Vehicles using the CARLA Simulator: A Study on Performance under Wet and Dry Weather Conditions
* **Penulis:** Roza Al-Hindawi, Taqwa I. Alhadidi, Mohammad Adas
* **Tahun:** 2024
* **Venue:** arXiv preprint
* **DOI / URL:** [arXiv:2405.01504](https://arxiv.org/abs/2405.01504)
* **Klaster:** G
* **Alasan Relevan:** Mengimplementasikan dan memvalidasi pengendali longitudinal PID untuk Adaptive Cruise Control (ACC) secara langsung di dalam simulator kendaraan, mengukur performa transien kecepatan, respon rem/gas, dan jarak aman di berbagai kondisi dinamis.

#### 24. Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving
* **Penulis:** Qitao Weng, Heechul Yun
* **Tahun:** 2026
* **Venue:** ACM/IEEE International Conference on Cyber-Physical Systems (ICCPS 2026) / arXiv preprint
* **DOI / URL:** [arXiv:2605.29138](https://arxiv.org/abs/2605.29138)
* **Klaster:** G
* **Alasan Relevan:** Membedah trade-off krusial antara akurasi model visi dan *end-to-end latency* (waktu sensing ke aktuasi) pada kendaraan otonom. Menyajikan analisis penting bahwa peningkatan akurasi visual tidak ada gunanya jika latensi inferensi memperlambat pengereman/reaksi kendaraan.

#### 25. An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility Based on RLS with Multiple Constraints
* **Penulis:** Jeongwoo Lee, Kwangseok Oh
* **Tahun:** 2025
* **Venue:** Electronics (MDPI), Vol. 14, Issue 20, Art. 4111
* **DOI / URL:** [DOI: 10.3390/electronics14204111](https://doi.org/10.3390/electronics14204111)
* **Klaster:** G
* **Alasan Relevan:** Membahas kompensasi ketertinggalan aktuator (*actuator delay*) dan keterbatasan kontrol PID fixed-gain konvensional pada pelacakan kecepatan longitudinal, menyediakan formula kontrol adaptif yang stabil terhadap fluktuasi latensi.

---

## Log Kueri Pencarian Literatur

Seluruh paper di atas disaring menggunakan kombinasi kueri sistematis melalui Google Scholar, arXiv API, IEEE Xplore, dan MDPI:

```text
1. "traffic sign detection" "YOLO" lightweight real-time GTSDB OR TT100K arxiv
2. "The Mapillary Traffic Sign Dataset for Detection and Classification on a Global Scale" Ertler arxiv
3. "Euro Truck Simulator 2" autonomous driving OR ADAS OR "traffic sign" arxiv OR IEEE
4. "CARLA: An Open Urban Driving Simulator" Dosovitskiy arxiv
5. "Playing for Data: Ground Truth from Computer Games" Richter arxiv
6. "Intelligent Speed Adaptation" "traffic sign recognition" OR "speed limit" ADAS arxiv OR IEEE OR MDPI
7. "Intelligent Speed Adaptation from Appearance" arxiv OR hal
8. "traffic sign" tracking "temporal" OR "Kalman filter" OR "video" detection ADAS arxiv
9. "Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving" arxiv
10. "longitudinal control" PID "adaptive cruise control" simulator CARLA autonomous driving arxiv OR IEEE
11. "latency" "autonomous driving" "perception" "control" "end-to-end" arxiv OR IEEE 2020..2025
12. "Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving" arxiv
13. "Synset Signset Germany" arxiv
14. "Self-ensembling for visual domain adaptation" French ICLR arxiv
15. "On Calibration of Modern Neural Networks" Guo Pleiss ICML arxiv
16. "Traffic-Sign Detection and Classification in the Wild" Zhu CVPR 2016
17. "traffic sign detection" YOLOv8 GTSDB OR TT100K arxiv OR MDPI 2023..2025
18. "speed limit" "Permanent Magnet Synchronous Motor" ETASR 2024 OR 2025
19. "ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts" doi authors
20. site:arxiv.org "Euro Truck Simulator 2" OR "ETS2"
21. "Using Images from a Video Game to Improve the Detection of Truck Axles" arxiv OR IEEE OR MDPI
22. "An Incremental Framework for Video-Based Traffic Sign Detection, Tracking, and Recognition" IEEE
23. "An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility" MDPI
24. "YOLO-TS" traffic sign arxiv
25. "Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot" arxiv
```
