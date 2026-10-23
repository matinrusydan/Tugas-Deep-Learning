# Analisis Gap Penelitian (Research Gap Analysis) - Edisi Revisi Integritas (Fase 4.8)
## Sistem ADAS Berbasis Simulator (ETS2 + GTSRB)

Dokumen ini menyajikan identifikasi gap penelitian ilmiah berbasis bukti (*evidence-based research gaps*) yang diekstraksi dari pemetaan 25 paper rujukan terverifikasi (2021–2026), analisis kebaruan ide riset di simulator Euro Truck Simulator 2 (ETS2), evaluasi kelayakan teknis pada laptop NVIDIA RTX 3050 (4 GB VRAM), serta perumusan 3 kandidat arah penelitian. Dokumen ini telah diaudit dan diperbarui pada **Fase 4.7** dengan penerapan rubrik kualitatif terstandarisasi untuk seluruh komponen loop tertutup, integrasi audit repositori komunitas (ETSAuto & ETS2LA), serta pelabelan hipotesis teoretis secara transparan.

---

## 1. Identifikasi Gap Penelitian Berbasis Bukti Literatur

Berdasarkan pemetaan pada [`literature/mapping.md`](file:///c:/laragon/www/TUGAS%20Deep%20Learning/literature/mapping.md), teridentifikasi 4 gap penelitian utama dalam literatur ilmiah:

### Gap 1: Diskoneksi antara Persepsi Rambu Visual dan Kontrol Aktuasi Tertutup (*Perception-Control Decoupling*)
* **Deskripsi Gap:** Sebagian besar riset *Traffic Sign Recognition* (TSR) berhenti pada evaluasi akurasi citra statis offline, sementara riset kontrol kendaraan (ACC/PID) mengasumsikan sensor ideal atau peta digital sempurna tanpa memperhitungkan galat, kedipan (*flicker*), dan dinamika inferensi model *Deep Learning*.
* **Bukti Pendukung dari Literatur:**
  * Paper TSR mutakhir (*Alsiyeu 2024, Farzipour 2023, Kuros 2022, Vieira 2025, Chen 2025, Ibrahim 2025, Lin 2025*) hanya menguji model pada dataset statis (GTSRB, TT100K, GTSDB) dan melaporkan akurasi/mAP tinggi, namun **tidak pernah mengintegrasikan model ke dalam loop aktuasi kendaraan secara dinamis**.
  * Paper kontrol longitudinal dan ACC di simulator (*Al-Hindawi 2024, Liang 2024, Lee 2025*) menguji kontroler PID dengan mengasumsikan sinyal sensor kedalaman/radar ideal di CARLA atau model dinamika analitis, tanpa memperhitungkan ketidakpastian (*uncertainty*) deteksi visual.
  * Studi Intelligent Speed Assistance (ISA) pada pengemudi truk komersial (*De Vos et al. 2023*) mengandalkan peta digital GPS (*pre-mapped database*), bukan pembacaan rambu visual dinamis.
  * Studi ADAS video TSR oleh *Urbina-Dominguez et al. (2026)* hanya bersifat penasehat audio pasif (*voice alert* di kabin), tanpa loop kendali aktif ke pedal gas dan rem fisik.
* **Evaluasi Kualitatif:**
  * **Novelty:** **Tinggi** (Menjembatani domain computer vision dan kontrol cyber-physical secara closed-loop).
  * **Feasibility:** **Sedang** *(dinilai ulang dari Tinggi ke Sedang sesuai rubrik: mengintegrasikan model deep learning ke loop aktuasi tertutup via vgamepad/SDK membawa tantangan timing loop kontrol fisik, penanganan jitter latensi, dan sinkronisasi inter-process communication)*.

---

### Gap 2: Karakterisasi dan Penanganan *Reality Gap* Render Game 3D terhadap Model GTSRB (*Real-to-Sim Domain Gap*)
* **Deskripsi Gap:** Model klasifikasi yang dilatih menggunakan dataset foto dunia nyata Jerman (GTSRB) mengalami degradasi performa saat dihadapkan pada citra render grafis sintetis simulator 3D, khususnya dari sudut pandang kabin pengemudi (*cockpit/windshield view*).
* **Bukti Pendukung dari Literatur:**
  * *Sielemann et al. (2024)* membuktikan secara empiris bahwa model ResNet yang dilatih pada GTSRB nyata (akurasi in-domain 99.9%) mengalami penurunan akurasi sebesar **12.5 persentase poin** pada dataset kembaran sintetis *Signset OGRE* (turun ke 87.4%) dan drop **22.8 persentase poin** pada *CATERED* (turun ke 77.1%) akibat perbedaan mikro-tekstur dan pencahayaan grafis 3D (Hal. 6, Tabel II).
  * *Marcomini & Cunha (2025)* memvalidasi bahwa citra ETS2 dapat digunakan melatih detektor objek (mAP 98.49%–99.06%), namun studinya **hanya menguji deteksi gandar truk dari sudut pandang kamera pinggir jalan (*roadside view*)** (Hal. 7, 12), bukan rambu lalu lintas dari balik kaca kabin truk (*cockpit view*) yang terdistorsi oleh pantulan kaca, wiper, dan cuaca dinamis.
  * **Tidak ditemukan dalam penelusuran** penelitian yang menguji perilaku **Temperature Scaling** (kalibrasi probabilitas) saat model menghadapi domain shift dari foto nyata GTSRB ke render kabin ETS2.
* **Evaluasi Kualitatif:**
  * **Novelty:** **Sedang – Tinggi** (Karakterisasi domain gap GTSRB pada perspektif kabin ETS2).
  * **Feasibility:** **Sedang** *(evaluasi domain gap dan mitigasi memerlukan perekaman video rute ETS2 dan anotasi moderat 100–300 frame rambu)*.

---

### Gap 3: Trade-off Jendela *Temporal Debouncing* terhadap Keselamatan Kontrol Longitudinal
* **Deskripsi Gap:** **Tidak ditemukan** formulasi dan evaluasi empiris mengenai bagaimana panjang jendela filtrasi temporal (*temporal voting window*) mempengaruhi perilaku aktuasi pengereman fisik kendaraan (latensi respon vs risiko salah intervensi sesaat).
* **Bukti Pendukung dari Literatur:**
  * *Lazar et al. (2026)* membuktikan bahwa rambu mengalami distorsi perspektif non-linear yang tajam saat kendaraan mendekati rambu (*vehicle approach*), memicu fragmentasi tracking pada filter linier standar (Hal. 4, 10).
  * *Urbina-Dominguez et al. (2026)* menunjukkan bahwa voting konsistensi 3–5 frame memangkas *redundant voice alerts* sebesar 73% (tingkat deteksi 94.7%), namun pengujian mereka hanya pada notifikasi audio pasif tanpa dampak fisik aktuator (Hal. 1, 22).
* **Hipotesis Dinamika Debouncing ($k$):**
  Pada loop tertutup kendali fisik: jika jendela debouncing terlalu pendek ($k=1$ frame), fluktuasi sesaat akibat bayangan pohon atau oklusi tiang diproyeksikan memicu pengereman mendadak yang membahayakan kenyamanan berkendara; sebaliknya, jika terlalu panjang ($k \ge 7$ frame), pengereman diproyeksikan terlambat sehingga truk melanggar batas zona kecepatan baru (*speed overshoot*). Hipotesis trade-off ini memerlukan verifikasi empiris terukur di simulator.
* **Evaluasi Kualitatif:**
  * **Novelty:** **Tinggi** (Formulasi trade-off temporal filtering pada closed-loop control).
  * **Feasibility:** **Sedang** *(dinilai ulang dari Tinggi ke Sedang sesuai rubrik: memerlukan pengujian berulang skenario transisi batas kecepatan di simulator dengan sinkronisasi buffer temporal dan dinamika rem truk)*.

---

### Gap 4: Anggaran Latensi *Sensing-to-Actuation* pada Arsitektur Simulator-in-the-Loop Berbagi GPU (Laptop RTX 3050)
* **Deskripsi Gap:** Riset sistem otonom umumnya mengandalkan workstation multi-GPU (A100, RTX 4090, Jetson AGX). Sangat sedikit literatur yang mengevaluasi pipeline ADAS eksternal yang harus berbagi VRAM dan komputasi GPU secara bersamaan dengan game simulasi 3D beresolusi tinggi pada GPU laptop entry-level.
* **Bukti Pendukung dari Literatur:**
  * *Weng & Yun (2026)* menunjukkan bahwa pada periode kontrol nominal 50 ms (20 Hz), operasi aman bertahan pada injected delay $\le 100\text{ ms}$, namun mengalami keruntuhan keselamatan (*failure cliff*) di mana tabrakan melonjak drastis pada delay $150\text{ ms}$ (Hal. 3, 4).
  * *Chen et al. (2022)* (Openpilot) menunjukkan sistem L2 dapat berjalan pada single device, namun diuji pada prosesor perangkat terpisah (*dedicated SoC Snapdragon 845* atau dedicated GPU), bukan arsitektur di mana simulator grafis 3D dan model deep learning berbagi GPU yang sama (Hal. 12).
* **Evaluasi Kualitatif:**
  * **Novelty:** **Sedang** (Fokus pada rekayasa sistem dan efisiensi edge deployment).
  * **Feasibility:** **Sedang** *(dinilai ulang dari Tinggi ke Sedang sesuai rubrik terpadu: mengoptimalkan alokasi latensi sensing-to-actuation dan konsumsi VRAM pada hardware laptop RTX 3050 (4 GB VRAM) yang berbagi sumber daya dengan rendering grafis 3D aktif ETS2 melibatkan profiling CUDA, asinkronitas proses, dan manajemen throttling termal; angka latensi <5 ms dan VRAM <200 MB merupakan hipotesis desain awal yang **belum diukur secara empiris di sistem kita**)*.

---

## 2. Analisis Kebaruan Ide (Novelty Statement Terkalibrasi)

### Metodologi Penelusuran Terarah:
Penelusuran dilakukan secara terarah menggunakan Web Search Engine yang mengindeks repositori publik GitHub, preprint server arXiv, dan basis data penerbit ilmiah (MDPI, IEEE Xplore, Springer).
* **Daftar Kueri Penelusuran yang Dijalankan:**
  1. `"Euro Truck Simulator 2" OR "ETS2" "traffic sign" OR "speed limit" "ADAS" OR "autonomous"`
  2. `"Euro Truck Simulator 2" "traffic sign recognition" OR "traffic sign classification"`
  3. `site:github.com "ETS2LA" OR "Euro Truck Simulator 2" lane assist speed limit`
  4. `site:github.com "europilot"`
  5. `"ETS2LA" "navigationSpeedLimit" OR "speed limit" "telemetry"`
  6. `"Lyric0620/ETSAuto" OR "Yutong-gannis/ETSAuto" "Euro Truck Simulator 2" LCC FCW ACC`
  7. `site:github.com/Yutong-gannis/ETSAuto`
  8. `site:github.com/RenCloud/scs-sdk-plugin "speed_limit" OR "speedLimit"`
  9. `"traffic sign" ("speed adaptation" OR "intelligent speed adaptation") ("CARLA" OR "autonomous vehicle") "closed-loop"`

### Pemeriksaan Bukti Repositori Komunitas Terdekat:

| Proyek Komunitas & Tautan | Memakai Model Visi? | Mengenali Rambu Kecepatan Visual? | Membaca Batas Kecepatan dari Telemetri? | Memiliki Fitur ACC? | Bukti Spesifik File / README |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **ETSAuto**<br>([`github.com/Yutong-gannis/ETSAuto`](https://github.com/Yutong-gannis/ETSAuto))<br>*(diakses 23 Okt 2026)* | **YA** | **TIDAK** | **TIDAK** | **TIDAK** | *Kutipan persis README.md:* `### Perception\nUse yolov6 to detect objects, clrnet to detect lane\n\n### Control\nUse PID and pure pursuit to control\n\n### Plan\nUse finite state machine`. Tidak ada modul pengenalan rambu batas kecepatan (TSR/speed limit adaptation). |
| **ETS2LA**<br>([`github.com/ETS2LA/ETS2LA`](https://github.com/ETS2LA/ETS2LA))<br>*(diakses 23 Okt 2026)* | **YA** | **TIDAK** | **YA** | **YA** | Menggunakan model visi untuk deteksi marka jalur (*lane detection*). Mengekstrak batas kecepatan jalan langsung dari plugin telemetri SDK pada field `navigation.speedLimit`. *Kutipan persis rilis v2026.10.5159 (15 Okt 2026):* `- feat Added Speedlimit Offset settings, allowing you to offset speedlimits by a static value and percentage.` (mengatur offset pada limit telemetri navigasi GPS; tidak membaca rambu visual). |
| **Europilot**<br>([`github.com/marsauto/europilot`](https://github.com/marsauto/europilot)) | **YA** | **TIDAK** | **TIDAK** | **TIDAK** | Framework Python/Keras untuk kemudi lateral (*steering*) monokular; tidak memiliki kontrol longitudinal, ACC, maupun pengenal rambu. |

### Audit Karya di Simulator Lain & Kendaraan Nyata (Tanpa Filter Tahun):
Berdasarkan audit verifikasi mendalam terhadap karya-karya terkait autonomous driving:
1. **Codevilla et al. (2018/2019)** (*End-to-end Driving via Conditional Imitation Learning*, arXiv:1710.02410 / ICCV 2019):
   - *Fokus Sebenarnya:* Meneliti conditional imitation learning (CIL/CILRS) di CARLA dengan perintah navigasi diskrit (belok kiri/kanan, lurus) menggunakan kamera RGB depan.
   - *Klarifikasi Atribusi:* Tidak membangun modul pengenalan rambu batas kecepatan visual dan tidak mengintegrasikannya dengan kontroler adaptasi kecepatan PID.
2. **Martinez et al. (2017)** (*Beyond Grand Theft Auto V*, ECCV 2018 Workshop):
   - *Fokus Sebenarnya:* Mengembangkan framework ekstraksi ground truth semantik 2D/3D dari game GTA V secara otomatis.
   - *Klarifikasi Atribusi:* Tidak mengimplementasikan pipeline adaptasi batas kecepatan closed-loop ataupun klasifikasi rambu GTSRB.
3. **Vlassenroot et al. (2007)** (*Driving with intelligent speed adaptation: An evaluation study*, DOI: 10.1016/j.trf.2006.07.001):
   - *Fokus Sebenarnya:* Studi uji coba Intelligent Speed Adaptation (ISA) pada kendaraan nyata di Ghent menggunakan batas kecepatan digital via peta GPS (*geofencing*) dengan pedal gas aktif (*active accelerator pedal*).
   - *Klarifikasi Atribusi:* Sistem bekerja murni berbasis GPS, tanpa visi komputer maupun model deep learning.
4. **Al-Hindawi et al. (2024)** (arXiv:2405.01504):
   - *Fokus Sebenarnya:* Evaluasi performa Adaptive Cruise Control (ACC) di CARLA berdasarkan sensor jarak/radar terhadap kendaraan depan pada permukaan jalan basah dan kering.
   - *Klarifikasi Atribusi:* Tidak mengintegrasikan modul deteksi rambu batas kecepatan (*traffic sign recognition*).

*Kesimpulan Penelusuran Tanpa Filter Tahun:*
Karya yang secara khusus mengintegrasikan pipeline pengenalan rambu batas kecepatan visual (computer vision) dengan kontrol aktuasi adaptif tertutup (*closed-loop speed adaptation*) pada kendaraan berat di ETS2 maupun simulator lain **tidak ditemukan pada penelusuran ini**.

### Rumusan Kebaruan (Novelty Statement):
> "Berdasarkan penelusuran terarah per **23 Oktober 2026** pada repositori kode publik (GitHub) dan basis data ilmiah (arXiv, IEEE Xplore, MDPI, Springer):
> Karya terdekat di ranah komunitas simulator ETS2 adalah **ETSAuto** yang membangun modul visi LCC/FCW tanpa kendali longitudinal/ACC/rambu, serta **ETS2LA** yang menyediakan kontrol ACC namun mengekstrak batas kecepatan rute langsung dari telemetri GPS tanpa visi komputer.
> Sementara di simulator CARLA dan kendaraan nyata, integrasi TSR closed-loop telah dikaji pada mobil penumpang, namun belum pernah diarahkan pada dinamika truk trailer di ETS2 dengan evaluasi domain gap model GTSRB.
> Dengan demikian, integrasi persepsi rambu visual murni (GTSRB ResNet18 + Temperature Scaling) ke dalam loop kendali longitudinal adaptif tertutup (PID Speed Adaptation) di simulator ETS2 **tidak ditemukan dalam penelusuran**."

---

## 3. Tiga Kandidat Arah Penelitian

* **Rubrik Penilaian Kelayakan Teknis (Feasibility):**
  * *Tinggi:* Komponen murni inferensi/statis atau evaluasi offline; SDK/model siap pakai tanpa integrasi kontrol cyber-physical atau pembuatan dataset baru.
  * *Sedang:* Melibatkan integrasi loop tertutup (*closed-loop actuation*), sinkronisasi inter-process communication (IPC) multi-threading, resiko dinamika pengereman/kontroler feedback, atau memerlukan pembuatan/anotasi dataset moderat (100–300 citra).
  * *Rendah:* Memerlukan multi-GPU cluster, pelatihan arsitektur pondasi dari nol, atau manipulasi memory binary simulator tanpa API resmi.

---

### Kandidat Arah 1 (Rekomendasi Utama)
> **"Integrasi Closed-Loop ADAS Speed Limit Adaptation pada Euro Truck Simulator 2: Investigasi Pengaruh Temporal Debouncing dan Kalibrasi Model terhadap Stabilitas Kontrol Longitudinal"**

* **Fokus Utama:**
  Membangun sistem simulator-in-the-loop tertutup lengkap. Meneliti bagaimana variasi panjang jendela filtrasi temporal ($k=1, 3, 5, 7$ frame) dan ambang keyakinan terkalibrasi (*Temperature Scaling*) mempengaruhi perilaku pengereman fisik truk, *speed overshoot*, dan latensi respon saat transisi zona batas kecepatan di ETS2.
* **Rumusan Masalah:**
  1. Bagaimana pengaruh panjang jendela *temporal debouncing* ($k$) terhadap tingkat intervensi pengereman salah dan keterlambatan respon pengereman truk saat mendeteksi rambu baru?
  2. Apakah penerapan *Temperature Scaling* pasca-latih pada ResNet18 mampu meredam intervensi keliru akibat *overconfidence* pada citra rambu berkualitas rendah di ETS2?
  3. Bagaimana kinerja kontroler PID longitudinal dalam meminimalkan *speed overshoot* pada dinamika truk bermuatan di ETS2?
* **Metrik Evaluasi:**
  * *Persepsi:* Event Detection Rate (%), Recognition Horizon (meter/detik), Expected Calibration Error (ECE).
  * *Kontrol & Dinamika Kendaraan:* Speed Overshoot (km/jam), Time-to-Settle (detik), Maximum Deceleration ($m/s^2$), End-to-End Control Latency (ms).
* **Evaluasi Kualitatif:**
  * **Novelty:** **Tinggi** (Menghubungkan persepsi rambu visual terkalibrasi ke dinamika kontrol kendaraan berat loop tertutup).
  * **Feasibility:** **Sedang** *(dinilai ulang dari Tinggi ke Sedang: melibatkan integrasi cyber-physical loop tertutup, sinkronisasi threading, dan penyetelan gain PID pengereman dinamis di simulator)*.
  * **Rencana Desain Sistem:** Memisahkan thread capture-inferensi dan thread kontrol aktuasi untuk meminimalkan *blocking latency*.

---

### Kandidat Arah 2
> **"Analisis dan Mitigasi Domain Gap (Real-to-Sim) Model Klasifikasi Rambu GTSRB pada Perspektif Kabin Simulator Euro Truck Simulator 2"**

* **Fokus Utama:**
  Fokus mendalam pada aspek *computer vision*: mengukur degradasi akurasi ResNet18 GTSRB saat menerima frame rambu ETS2 pada berbagai variasi cuaca dan mengevaluasi teknik pra-pemrosesan citra kontras (CLAHE, normalisasi warna YUV) untuk memulihkan akurasi tanpa melatih ulang seluruh model.
* **Rumusan Masalah:**
  1. Seberapa besar penurunan akurasi (*cross-domain accuracy drop*) model ResNet18 GTSRB saat diuji pada rambu lalu lintas hasil render game ETS2 dari sudut pandang kabin?
  2. Apakah teknik pra-pemrosesan citra (CLAHE/YUV) efektif memitigasi domain gap visual antara foto dunia nyata Jerman dan render grafis ETS2 pada kondisi cuaca buruk?
* **Evaluasi Kualitatif:**
  * **Novelty:** **Sedang – Tinggi** (Karakterisasi mendalam domain gap perspektif kabin).
  * **Feasibility:** **Sedang** *(membutuhkan perekaman video rute dan anotasi manual bounding box 100–300 frame rambu di ETS2)*.

---

### Kandidat Arah 3
> **"Optimasi Efisiensi Komputasi dan Alokasi Latensi Pipeline ADAS Monokular Real-Time pada GPU Laptop Entry-Level"**

* **Fokus Utama:**
  Berfokus pada rekayasa sistem edge deployment: memetakan alokasi waktu (*latency budget breakdown*) antara proses screen capture, deteksi ROI, klasifikasi ResNet18, dan aktuasi virtual gamepad saat GPU RTX 3050 menjalankan game ETS2 pada beban grafis tinggi (60 FPS, 1080p). Batas latensi $\le 50\text{ ms}$ dan alokasi sumber daya ditetapkan sebagai **target desain** sistem (*engineering design goal*) yang perlu diuji dan dibuktikan secara empiris, bukan kesimpulan yang telah terbukti.
* **Rumusan Masalah:**
  1. Bagaimana distribusi latensi end-to-end dari screen capture hingga aktuasi kontrol pada arsitektur satu GPU berbagi dengan game 3D?
  2. Apakah penerapan optimasi kuantisasi (FP16/TensorRT) pada pipeline persepsi mampu menjaga total latensi loop di bawah batas aman 50 ms tanpa mengorbankan akurasi klasifikasi?
* **Evaluasi Kualitatif:**
  * **Novelty:** **Sedang** (Fokus pada optimasi rekayasa sistem dan profiling perangkat keras).
  * **Feasibility:** **Sedang** (Memerlukan profiling CUDA mendalam dan integrasi TensorRT).

---

## 4. Kesimpulan Rekomendasi untuk Proposal Skripsi

Berdasarkan hasil audit komprehensif literatur dan analisis kelayakan teknis:
* **Kandidat Arah 1** sangat direkomendasikan sebagai judul dan arah penelitian skripsi. Arah ini memberikan kontribusi ilmiah yang seimbang antara *computer vision* terapan (klasifikasi GTSRB + kalibrasi probabilitas) dan *sistem kontrol cyber-physical* (temporal debouncing + PID speed adaptation di ETS2).
* Mengenai kelayakan komputasi: meskipun inferensi ResNet18 FP16 secara teoretis ringan, performa *end-to-end*, latensi aktual per frame, dan konsumsi memori saat berbagi GPU bersama game ETS2 **belum diukur secara empiris** (akan diukur secara langsung sebagai bagian eksperimen penelitian).
* Seluruh pipeline diproyeksikan secara realistis dapat diselesaikan oleh satu mahasiswa S1 dalam rentang waktu skripsi (4–6 bulan) di atas laptop NVIDIA RTX 3050 dengan strategi target desain yang terukur.
