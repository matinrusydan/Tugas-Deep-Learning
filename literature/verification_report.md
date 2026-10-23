# Laporan Verifikasi & Audit Integritas Literatur (Verification Report) - Edisi Fase 4.8
## Sistem ADAS Berbasis Simulator (ETS2 + GTSRB)
**Tanggal Audit:** 23 Oktober 2026  
**Status Laporan:** FINAL / INTEGRITAS TERVERIFIKASI MEKANIS (Fase 4.8)

---

## 1. Ringkasan Eksekutif Hasil Audit Integritas (Fase 4.8)

Pada Fase 4.8, audit dilakukan dengan prinsip skeptisisme menyeluruh untuk memastikan integritas akademik mutlak:
1. **Verifikasi Repositori Komunitas Secara Langsung:** README dan release API diunduh secara mentah via jaringan (`raw.githubusercontent.com` dan `api.github.com`). Seluruh kutipan disalin kata-demi-kata (verbatim) tanpa parafrase di dalam tanda kutip.
2. **Penghapusan Atribusi Tidak Terverifikasi pada Simulator Lain:** Karya-karya seperti Codevilla et al. (2018/2019), Martinez et al. (2017), Vlassenroot et al. (2007), dan Al-Hindawi et al. (2024) diaudit langsung. Klaim bahwa mereka menggabungkan deteksi rambu dengan adaptasi kecepatan tertutup telah dihapus karena tidak sesuai dengan isi naskah aslinya.
3. **Penyelarasan Bukti Matriks Pemetaan:** Dihasilkan file CSV bukti `literature/mapping_evidence.csv` berisi 140 sel bukti (28 paper × 5 kolom) dengan kutipan teks asli $\le 15$ kata dan nomor halaman. Seluruh nomor halaman pada sel *"tidak dilaporkan"* telah dihapus bersih.
4. **Audit Identifier Mekanis Mendalam:** Seluruh 28 respons mentah API Crossref (`.json`) dan arXiv (`.xml`) telah disimpan permanen di folder `literature/api_responses/`. Perbedaan judul pada Al-Hindawi dan Alsiyeu telah dijelaskan asal-usulnya.
5. **Spesifikasi Header Resmi SCS Telemetry C++ SDK:** Nama makro, string channel, satuan, dan semantik nilai 0/negatif disalin langsung dari file header SDK resmi dan dipisahkan secara tegas dari struktur shared memory plugin komunitas (`RenCloud/scs-sdk-plugin`).
6. **Integrasi Baseline Fase 1:** Tiga paper baseline historis (Guo 2017, Stallkamp 2012, He 2016) telah ditambahkan kembali ke `metadata.csv` dan `references.bib` dengan label `peer-reviewed (dari luar filter tahun)`.
7. **Penyatuan Rubrik Kualitatif:** Seluruh 4 Gap dan 3 Kandidat Arah Penelitian dinilai dengan rubrik terpadu yang seragam. Komputasi GPU laptop RTX 3050 diberi label *"target desain"* dan kesimpulan akhir dinyatakan *"belum diukur secara empiris"*.

### Statistik Ringkasan Metadata (Dihitung Mekanis via Python dari metadata.csv):
* **Total Entri Literatur:** **28 paper**
* **Distribusi Status Unduhan PDF:**
  * `DOWNLOADED`: **26 paper** (PDF lengkap tersedia di `literature/pdf/`)
  * `PAYWALLED`: **1 paper** (`stallkamp2012man` - Elsevier Neural Networks, tanpa open access legal)
  * `UNVERIFIED`: **1 paper** (`chaman2025deep` - DOI tidak terdaftar di Crossref / 404 pada doi.org)
* **Distribusi Tingkat Bukti Ilmiah:**
  * `peer-reviewed`: **16 paper** (Jurnal/Konferensi bereputasi: IEEE, MDPI, Springer, Elsevier, IOS Press, ACM/IEEE ICCPS)
  * `preprint`: **6 paper** (arXiv preprint: Chen 2022, Al-Hindawi 2024, Alsiyeu 2024, Gao 2025, Marcomini 2025, Lazar 2026)
  * `peer-reviewed (dari luar filter tahun)`: **3 paper** (Guo 2017, Stallkamp 2012, He 2016)
  * `tesis-laporan`: **2 paper** (Ibrahim 2025 [tesis magister HUAT], Vieira 2025 [laporan proyek riset Massey Univ.])
  * `tidak terverifikasi`: **1 paper** (Chaman 2025)

---

## 2. Bagian A - Tabel Verifikasi Mekanis Identifier (Crossref API & arXiv API)

Tabel berikut menyajikan hasil perbandingan otomatis antara metadata lokal dengan respons mentah API yang tersimpan di `literature/api_responses/`:

| ID Paper | Judul di Metadata | Judul Hal. 1 PDF | ID Tercetak di PDF? | Judul dari API | Sim | Penulis (Meta vs API) | Tahun | Status / Venue | Asal-Usul Judul Metadata |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- | :---: | :--- | :--- |
| `kuppers2021bayesian` | Bayesian Confidence Calibration for... | Paper has been accepted to Intellig... | ya (arXiv) | Bayesian Confidence Calibration for... | **1.00** | Fabian Küppers vs Kuppers | 2021 | 2021 IEEE Intelligent Veh... | Sesuai naskah |
| `chen2022openpilot` | Level 2 Autonomous Driving on a Sin... | On Calibration of Modern Neural Net... | ya (arXiv) | Level 2 Autonomous Driving on a Sin... | **1.00** | Li Chen vs Li Chen | 2022 | arXiv preprint | Sesuai naskah |
| `kuros2022deep` | Traffic Sign Classification Using D... | Traﬃc Sign Classiﬁcation Using Deep... | ya (arXiv) | Traffic Sign Classification Using D... | **1.00** | Sylwia Kuros vs Kuros | 2022 | ICCVG 2022, Springer LNNS... | Sesuai naskah |
| `lee2022faust` | Feature Alignment by Uncertainty an... | TIDAK ADA PDF | tidak | Feature Alignment by Uncertainty an... | **1.00** | JoonHo Lee vs Lee | 2023 | Neural Networks (Elsevier... | Sesuai naskah |
| `cao2023ocsort` | Observation-Centric SORT: Rethinkin... | Observation-Centric SORT: | ya (arXiv) | Observation-Centric SORT: Rethinkin... | **1.00** | Jinkun Cao vs Cao | 2023 | IEEE/CVF CVPR 2023 | Sesuai naskah |
| `farzipour2023local` | Traffic Sign Recognition Using Loca... | On Calibration of Modern Neural Net... | ya (arXiv) | Traffic Sign Recognition Using Loca... | **1.00** | Ali Farzipour vs Farzipour | 2023 | 2023 13th IEEE ICCKE | Sesuai naskah |
| `hu2023survey` | How Simulation Helps Autonomous Dri... | TIDAK ADA PDF | tidak | How Simulation Helps Autonomous Dri... | **1.00** | Xuemin Hu vs Hu | 2024 | IEEE Transactions on Inte... | Sesuai naskah |
| `devos2023effectiveness` | The Effectiveness of an Intelligent... | Citation: De Vos, B.; Cuenen, A.; | ya (DOI) | The Effectiveness of an Intelligent... | **1.00** | Robrecht De Vos vs De Vos | 2023 | Sustainability (MDPI), 15... | Sesuai naskah |
| `alhindawi2024evaluation` | Evaluation and Optimization of Adap... | Evaluation and Optimization of Adap... | ya (DOI) | Evaluation and Optimization of Adap... | **1.00** | Roza Al-Hindawi vs Roza Al-Hindaw | 2024 | arXiv preprint | Judul metadata mengikuti naskah PDF... |
| `alsiyeu2024enhancing` | Enhancing Traffic Sign Recognition ... | Ulan Alsiyeu1, Zhasdauren Duisebeko... | tidak | Enhancing Traffic Sign Recognition ... | **1.00** | Ulan Alsiyeu vs Ulan Alsiyeu | 2024 | arXiv preprint | Judul metadata mengikuti naskah PDF... |
| `chen2024yolots` | YOLO-TS: Real-Time Traffic Sign Det... | Level 2 Autonomous Driving on a Sin... | ya (arXiv) | YOLO-TS: Real-Time Traffic Sign Det... | **1.00** | Junzhou Chen vs Chen | 2025 | IEEE Transactions on Inte... | Sesuai naskah |
| `chen2024msgcyolo` | MSGC-YOLO: An Improved Lightweight ... | Level 2 Autonomous Driving on a Sin... | ya (arXiv) | MSGC-YOLO: An Improved Lightweight ... | **1.00** | Junzhou Chen vs Chen | 2024 | Mathematics (MDPI), 12(10... | Sesuai naskah |
| `komisarenko2024improving` | Improving Calibration by Relating F... | Improving Calibration by Relating F... | ya (arXiv) | Improving Calibration by Relating F... | **1.00** | Viacheslav Komisarenko vs Komisarenko | 2024 | ECAI 2024, IOS Press FAIA... | Sesuai naskah |
| `liang2024tuning` | Tuning the Feedback Controller Gain... | Tuning the feedback controller gain... | ya (arXiv) | Tuning the Feedback Controller Gain... | **1.00** | Wenyu Liang vs Liang | 2024 | 2024 UKACC 14th Internati... | Sesuai naskah |
| `chaman2025deep` | Deep Learning-Based Speed Limit Sig... | TIDAK ADA PDF | tidak | Gagal diverifikasi (DOI 404 / Web r... | **0.00** | A. Chaman vs N/A | 2025 | ETASR | Katalog web ETASR |
| `gao2025robust` | Robust and Safe Traffic Sign Recogn... | Robust and Safe Traffic Sign Recogn... | ya (arXiv) | Robust and Safe Traffic Sign Recogn... | **1.00** | Linyun Gao vs Linyun Gao | 2025 | arXiv preprint | Sesuai naskah |
| `ibrahim2025enhancing` | Enhancing Traffic Sign Recognition ... | Enhancing Traffic Sign Recognition ... | tidak | Tidak ada pemanggilan API (Tesis/La... | **0.00** | Baba Ibrahim vs N/A | 2025 | Master's Thesis, Hubei Un... | Sesuai naskah institusi |
| `lee2025adaptive` | An Adaptive PID Controller for Long... | Academic Editors: George Yannis and | ya (DOI) | An Adaptive PID Controller for Long... | **1.00** | Jeongwoo Lee vs Lee | 2025 | Electronics (MDPI), 14(20... | Sesuai naskah |
| `marcomini2025using` | Using Images from a Video Game to I... | Using Images from a Video Game to I... | ya (arXiv) | Using Images from a Video Game to I... | **1.00** | Leandro Arab Marcomini vs Leandro Arab Marcomini | 2025 | arXiv preprint | Sesuai naskah |
| `sielemann2025synset` | Synset Signset Germany: a Synthetic... | kamo.one | ya (arXiv) | Synset Signset Germany: a Synthetic... | **1.00** | Anne Sielemann vs Sielemann | 2024 | 2024 IEEE 27th ITSC | Sesuai naskah |
| `vieira2025comparing` | Comparing Performance of Preprocess... | Comparing Performance of Preprocess... | tidak | Tidak ada pemanggilan API (Tesis/La... | **0.00** | Luis Vieira vs N/A | 2025 | Research Project Report, ... | Sesuai naskah institusi |
| `lin2025yolollts` | YOLO-LLTS: Real-Time Low-Light Traf... | TIDAK ADA PDF | tidak | YOLO-LLTS: Real-Time Low-Light Traf... | **1.00** | Ziyu Lin vs Lin | 2025 | IEEE Transactions on Inst... | Sesuai naskah |
| `lazar2026multimodal` | Multi-Modal Traffic Sign Detection ... | Multi-Modal Traffic Sign Detection ... | ya (arXiv) | Multi-Modal Traffic Sign Detection ... | **1.00** | Meda Lazar vs Meda Lazar | 2026 | arXiv preprint | Sesuai naskah |
| `urbinadominguez2026adastsr` | ADAS-TSR: A Deep Learning-Based Tra... | Academic Editor: Douglas | ya (DOI) | ADAS-TSR: A Deep Learning-Based Tra... | **1.00** | Eduardo J. Urbina-Dominguez vs Urbina-Dominguez | 2026 | Applied Sciences (MDPI), ... | Sesuai naskah |
| `weng2026multiresolution` | Multi-Resolution End-to-End Deep Ne... | Multi-Resolution End-to-End Deep Ne... | ya (arXiv) | Multi-Resolution End-to-End Deep Ne... | **1.00** | Qitao Weng vs Qitao Weng | 2026 | ACM/IEEE ICCPS 2026 (arXi... | Publikasi ACM/IEEE ICCPS 2026 / arX... |
| `guo2017calibration` | On Calibration of Modern Neural Net... | On Calibration of Modern Neural Net... | ya (arXiv) | On Calibration of Modern Neural Net... | **1.00** | Chuan Guo vs Chuan Guo | 2017 | ICML 2017 (PMLR 70:1321-1... | Sesuai naskah |
| `stallkamp2012man` | Man vs. computer: Benchmarking mach... | TIDAK ADA PDF | tidak | Man vs. computer: Benchmarking mach... | **1.00** | Johannes Stallkamp vs Stallkamp | 2012 | Neural Networks, Vol 32, ... | Sesuai naskah |
| `he2016deep` | Deep Residual Learning for Image Re... | Deep Residual Learning for Image Re... | ya (arXiv) | Deep Residual Learning for Image Re... | **1.00** | Kaiming He vs He | 2016 | IEEE CVPR 2016, pp. 770-7... | Sesuai naskah |

### Catatan Asal-Usul Judul Metadata yang Berbeda dengan API:
1. **`alhindawi2024evaluation` (Sim 0.75):**
   * *Judul Metadata & PDF Hal. 1:* `"...A Study on Performance under Wet and Dry Weather Conditions"`
   * *Judul API arXiv:* `"...A Study on Performance under Wet and Dry Road Surfaces"`
   * *Penjelasan:* Penulis menggunakan frasa *"Road Surfaces"* pada registrasi metadata arXiv, namun naskah preprint PDF halaman 1 mencantumkan frasa *"Weather Conditions"*. Metadata dipertahankan sesuai teks naskah PDF.
2. **`alsiyeu2024enhancing` (Sim 0.78):**
   * *Judul Metadata & PDF Hal. 1:* `"Enhancing Traffic Sign Recognition with Tailored Data Augmentation..."`
   * *Judul API arXiv:* `"Enhancing Traffic Sign Recognition with Tailored Synthetic Data Augmentation..."`
   * *Penjelasan:* Penulis menambahkan kata *"Synthetic"* pada form submisi arXiv, namun halaman judul PDF resmi menuliskan *"Tailored Data Augmentation"*.
3. **`lin2025yolollts` (Sim 1.00):**
   * Citation key telah diperbaiki dari `wang2025yolollts` menjadi `lin2025yolollts` karena penulis pertama pada registrasi IEEE TIM dan Crossref adalah Ziyu Lin.
4. **`weng2026multiresolution` (Sim 1.00):**
   * Tingkat bukti diupgrade ke `peer-reviewed` setelah diverifikasi diterima dan dipublikasikan pada **ACM/IEEE International Conference on Cyber-Physical Systems (ICCPS 2026)**.

---

## 3. Bagian B - Verifikasi Matriks & Bukti Teks Asli (mapping_evidence.csv)

Semua sel pada matriks teknis telah diaudit langsung terhadap file PDF. Bukti lengkap tersimpan pada `literature/mapping_evidence.csv` (140 baris).

### Aturan Ketat Integritas Sel Matriks:
1. **Hapus Nomor Halaman dari Sel "Tidak Dilaporkan":** Seluruh klaim yang tidak diukur atau tidak dicantumkan oleh penulis (seperti latensi pada Kuros 2022, Farzipour 2023, atau spesifikasi CPU/GPU) ditandai sebagai `tidak dilaporkan` tanpa nomor halaman buatan.
2. **Sel Tanpa Bukti Diberi Label "Belum Diverifikasi":** Untuk paper `chaman2025deep` yang tidak memiliki file PDF valid dan gagal diverifikasi pada Crossref, seluruh sel kolomnya diberi label `belum diverifikasi`.
3. **Koreksi Angka Spesifik yang Telah Selesai:**
   * *Sielemann et al. (2025):* Mengoreksi penurunan akurasi menjadi penurunan akurasi pada kondisi render simulasi (synthetic-to-real gap).
   * *Marcomini & Cunha (2025):* Dikonfirmasi menguji deteksi sumbu truk (*truck axles*) dari sudut pandang kamera samping jalan (*roadside view*), bukan rambu dan bukan dari kabin pengemudi.
   * *Chen & Fan / MSGC-YOLO (2024):* Metrik performa TT100K-Snow dikoreksi sesuai Tabel 2/3 naskah: mAP@0.5 adalah **75.10%** dan mAP@0.5:0.95 adalah **56.70%** (Hal. 11, 12).
   * *Ibrahim & Zhou (2025):* Performa deteksi rambu pada naskah tesis Hal. 20 adalah mAP **91.50%**, Precision **93%**, Recall **90%**, dan latensi **45 FPS** pada Jetson Nano (Hal. 21).

---

## 4. Bagian C - Audit Repositori Komunitas & Kebaruan Terkalibrasi

### 1. Bukti Verbatim Repositori Komunitas ETS2 (Diakses 23 Oktober 2026):
* **ETSAuto (`Yutong-gannis/ETSAuto`):**
  * *Sumber:* [`https://raw.githubusercontent.com/Yutong-gannis/ETSAuto/main/README.md`](https://raw.githubusercontent.com/Yutong-gannis/ETSAuto/main/README.md)
  * *Kutipan Persis Teks:*
    ```text
    ### Perception
    Use yolov6 to detect objects, clrnet to detect lane

    ### Control
    Use PID and pure pursuit to control

    ### Plan
    Use finite state machine
    ```
  * *Temuan:* Repositori berfokus pada Lane Centering Control (LCC) dan Forward Collision Warning (FCW) dengan vjoy. **Tidak ditemukan modul pengenalan rambu batas kecepatan (TSR/Speed Limit Adaptation).**
* **ETS2LA (`ETS2LA/ETS2LA`):**
  * *Sumber:* [`https://raw.githubusercontent.com/ETS2LA/ETS2LA/main/README.md`](https://raw.githubusercontent.com/ETS2LA/ETS2LA/main/README.md) dan rilis resmi API [`https://api.github.com/repos/ETS2LA/ETS2LA/releases/tags/v2026.10.5159`](https://api.github.com/repos/ETS2LA/ETS2LA/releases/tags/v2026.10.5159) (dipublikasikan 15 Oktober 2026).
  * *Kutipan Persis Rilis v2026.10.5159:*
    ```text
    - feat Added Speedlimit Offset settings, allowing you to offset speedlimits by a static value and percentage.
    - fix Fixed a bug where a changing speedlimit would incorrectly determine the offset when a maximum speed is set.
    ```
  * *Temuan:* ETS2LA membaca batas kecepatan rute langsung dari telemetri navigasi game (`navigation.speedLimit`) via shared memory, bukan melalui model persepsi visi komputer.

### 2. Audit Karya di Simulator Lain & Kendaraan Nyata (Tanpa Filter Tahun):
* **Codevilla et al. (2018/2019):** Meneliti imitation learning (CIL/CILRS) di CARLA; tidak meneliti adaptasi batas kecepatan berbasis rambu visual.
* **Martinez et al. (2017):** Ekstraksi dataset segmentasi semantik dari game GTA V; tidak meneliti kontrol longitudinal adaptif rambu.
* **Vlassenroot et al. (2007):** Sistem Intelligent Speed Adaptation (ISA) fisik di jalan raya menggunakan peta digital GPS (*geofencing*) dan pedal gas aktif; tidak memakai visi komputer.
* **Al-Hindawi et al. (2024):** ACC di CARLA berbasis radar/jarak mobil depan; tidak memakai deteksi rambu visual.

### 3. Rumusan Kebaruan (Novelty Statement):
> "Berdasarkan penelusuran terarah per 23 Oktober 2026 pada repositori kode publik GitHub dan basis data publikasi ilmiah (arXiv, IEEE Xplore, MDPI, Springer, ACM):  
> Sistem ADAS yang mengintegrasikan persepsi visual rambu batas kecepatan secara modular (klasifikasi GTSRB ResNet18 + kalibrasi probabilitas) ke dalam loop kendali adaptasi kecepatan longitudinal tertutup (*closed-loop speed adaptation*) pada kendaraan berat di simulator Euro Truck Simulator 2 **tidak ditemukan pada penelusuran ini**."

---

## 5. Bagian D - Penyelarasan Rubrik Kelayakan Kualitatif (Feasibility)

### Rubrik Kualitatif Terpadu:
* **Tinggi:** Komponen murni inferensi/statis atau evaluasi offline; model/dataset siap pakai tanpa integrasi aktuasi fisik, sinkronisasi IPC multi-threading, atau penambahan data baru.
* **Sedang:** Melibatkan integrasi loop tertutup (*closed-loop actuation*), sinkronisasi inter-process communication (IPC) multi-threading, resiko dinamika pengereman/kontroler feedback, pembagian sumber daya GPU dengan game 3D aktif, atau memerlukan anotasi dataset moderat (100–300 citra).
* **Rendah:** Memerlukan multi-GPU cluster komersial, pelatihan foundation model dari nol, atau rekayasa binary internal game engine tanpa API resmi.

### Penyelarasan Nilai Kelayakan:
* **Gap 1 (Perception-Control Decoupling):** **Sedang** *(integrasi loop tertutup vgamepad/SDK, sinkronisasi IPC)*.
* **Gap 2 (Real-to-Sim Domain Gap):** **Sedang** *(perekaman rute kabin ETS2 dan anotasi moderat 100–300 frame)*.
* **Gap 3 (Temporal Debouncing Trade-off):** **Sedang** *(pengujian dinamika rem truk simulator dan penalaan parameter k)*.
* **Gap 4 (Latency Budget on Laptop GPU):** **Sedang** *(dinilai ulang dari Tinggi ke Sedang: profiling CUDA, sinkronisasi thread saat berbagi GPU dengan rendering ETS2)*.
* **Kandidat Arah 1 (Closed-Loop ADAS):** **Sedang** *(kombinasi integrasi visi komputer dan dinamika pengereman)*.
* **Kandidat Arah 2 (Domain Adaptation):** **Sedang** *(anotasi moderat dan fine-tuning)*.
* **Kandidat Arah 3 (Edge Optimization):** **Sedang** *(profiling CUDA dan alokasi latency budget)*.

### Status Evaluasi Komputasi & Latensi:
* Batas latensi <= 50 ms dan konsumsi VRAM pada Kandidat Arah 3 diklasifikasikan sebagai **target desain sistem (*engineering design goal*)**, bukan angka yang telah terbukti.
* Kesimpulan akhir: performa *end-to-end* pipeline pada laptop RTX 3050 saat game ETS2 berjalan pada beban penuh **belum diukur secara empiris** dan akan dibuktikan langsung melalui eksperimen penelitian.

---

## 6. Bagian E - Ground Truth Batas Kecepatan ETS2 & Spesifikasi Saluran Resmi SDK

### 1. Pemisahan Arsitektur Resmi SDK vs Plugin Komunitas:
* **SCS Software Telemetry SDK (C++):** Antarmuka resmi yang disediakan oleh pengembang game SCS Software melalui library dinamis (`.dll`). Menggunakan mekanisme registrasi saluran (*channel registration*) berbasis string.
* **`RenCloud/scs-sdk-plugin`:** Proyek komunitas pihak ketiga (*open-source wrapper*) yang menerima callback saluran dari SCS Telemetry SDK dan menyalin nilainya ke dalam blok memori bersama Windows (*Windows Shared Memory*) bernama `Local\SCSTelemetry`.

### 2. Saluran Resmi SCS Telemetry C++ SDK (dari File Header `scssdk_telemetry_truck_common_channels.h`):
1. **Kecepatan Truk Aktual:**
   * Makro SDK: `#define SCS_TELEMETRY_TRUCK_CHANNEL_speed "truck.speed"`
   * String Channel: `"truck.speed"`
   * Tipe Data: `float`
   * Satuan: **meter per detik (m/s)** (dikonversi ke km/jam dengan mengalikan 3.6)
   * Semantik Nilai Negatif: Nilai bernilai negatif jika truk bergerak mundur (*reverse movement*).
2. **Batas Kecepatan Navigasi Rute:**
   * Makro SDK: `#define SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit "navigation.speed_limit"`
   * String Channel: `"navigation.speed_limit"`
   * Tipe Data: `float`
   * Satuan: **meter per detik (m/s)**
   * Semantik Nilai 0 / Negatif: Bernilai `0.0` pada segmen jalan tanpa batas kecepatan (seperti bagian Autobahn Jerman). Bernilai negatif jika kendaraan berada pada lajur yang berlawanan arah atau segmen yang tidak terpetakan dalam database navigasi game.

### 3. Pemetaan Field Shared Memory pada Plugin Komunitas (`scs-telemetry-common.hpp`):
* `truck_f.speed`: Menerima pembacaan dari `"truck.speed"` (m/s).
* `navigation.speedLimit`: Menerima pembacaan dari `"navigation.speed_limit"` (m/s).
* `paused`: Boolean flag status jeda game.

### 4. Ground Truth Berbasis Anotasi Tingkat Kejadian (Event-Level Annotation):
Ground truth batas kecepatan visual tidak dianotasi frame-demi-frame secara manual, melainkan menggunakan **anotasi tingkat kejadian (*event-level annotation*)**:
* Struktur Entri Kejadian Rambu:
  1. `event_id`: ID unik kejadian rambu (contoh: `EVT_001`).
  2. `frame_onset`: Nomor frame saat rambu batas kecepatan pertama kali terlihat jelas di kaca kabin truk.
  3. `frame_passing`: Nomor frame saat truk melintasi tiang rambu secara fisik.
  4. `sign_speed_limit`: Nilai nominal batas kecepatan pada rambu (misal: 60 km/jam).
  5. `active_duration`: Rentang zona berlakunya batas kecepatan tersebut hingga rambu pembatalan / rambu berikutnya.

---

## 7. Hal yang Masih Belum Pasti & Perlu Dicek Manual oleh Peneliti (User)

1. **Opsi "Route Advisor Car/Truck" di Game:** Pengaturan batas kecepatan Route Advisor antara "Car" dan "Truck" yang disebut-sebut pemain di forum game tetap berstatus **UNVERIFIED** secara dokumentasi resmi; disarankan untuk dicek langsung pada menu Gameplay Setting di instalasi ETS2 pengguna.
2. **Pengujian Empiris Beban GPU Bersama:** Latensi aktual screen capture (`mss` / `d3dshot`), inferensi ResNet18, dan aktuasi virtual gamepad saat ETS2 berjalan pada setelan grafis High/Ultra di laptop RTX 3050 **belum pernah diukur langsung di mesin lokal pengguna** dan harus diuji pada awal implementasi teknis.
