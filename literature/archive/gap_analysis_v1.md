# Analisis Gap Penelitian (Research Gap Analysis)
## Sistem ADAS Berbasis Simulator (ETS2 + GTSRB)

Dokumen ini menyajikan identifikasi gap penelitian ilmiah berbasis bukti (*evidence-based research gaps*) yang diekstraksi dari pemetaan 25 paper terverifikasi (2021–2026), analisis kebaruan ide riset di simulator Euro Truck Simulator 2 (ETS2), evaluasi kelayakan teknis pada laptop NVIDIA RTX 3050 (4 GB VRAM), serta perumusan 3 kandidat arah penelitian.

---

## 1. Identifikasi Gap Penelitian Berbasis Bukti Literatur

Berdasarkan pemetaan di [`literature/mapping.md`](file:///c:/laragon/www/TUGAS%20Deep%20Learning/literature/mapping.md), ditemukan 4 gap penelitian utama yang belum terselesaikan:

### Gap 1: Diskoneksi antara Persepsi Rambu Visual dan Kontrol Aktuasi Tertutup (*Perception-Control Decoupling*)
* **Deskripsi Gap:** Sebagian besar riset *Traffic Sign Recognition* (TSR) berhenti pada metrik klasifikasi citra statis terisolasi, sementara riset kontrol kendaraan mengasumsikan sensor ideal tanpa memperhitungkan galat dan dinamika inferensi model *Deep Learning*.
* **Bukti Pendukung dari Literatur:**
  * Paper TSR mutakhir (*Alsiyeu 2024, Farzipour 2023, Kuros 2022, Vieira 2025, Chen 2024, Ibrahim 2025, Wang 2025*) hanya menguji model pada dataset statis (GTSRB, TT100K, GTSDB) dan melaporkan akurasi/mAP tinggi, namun **tidak pernah mengintegrasikan model ke dalam loop aktuasi fisik kendaraan**.
  * Paper kontrol longitudinal dan ACC di simulator (*Al-Hindawi 2024, Liang 2024, Lee 2025*) menguji kontroler PID atau adaptif dengan mengasumsikan data sensor kedalaman/radar ground-truth yang sempurna atau batas kecepatan digital statis, tanpa memperhitungkan ketidakpastian (*uncertainty*) dan fluktuasi deteksi visual.
  * Studi Intelligent Speed Assistance (ISA) pada truk (*De Vos et al. 2023*) mengandalkan peta digital GPS (*pre-mapped database*), bukan pembacaan rambu kamera dinamis.
  * Studi ADAS video TSR oleh *Urbina-Dominguez et al. (2026)* hanya bersifat penasehat pasif (*voice alert* di kabin), tanpa loop tertutup ke pedal gas/rem.
* **Skor Evaluasi:**
  * **Novelty:** **4.5 / 5.0** (Menjembatani domain computer vision dan kontrol sistem secara tertutup).
  * **Feasibility:** **4.8 / 5.0** (Sangat layak diwujudkan via SCS Telemetry SDK dan virtual joystick).

---

### Gap 2: Karakterisasi dan Penanganan *Reality Gap* Render Game 3D terhadap Model GTSRB (*Real-to-Sim Domain Gap*)
* **Deskripsi Gap:** Model klasifikasi yang dilatih menggunakan dataset dunia nyata (GTSRB) mengalami degradasi akurasi yang signifikan saat dihadapkan pada citra render grafis sintetis simulator 3D, khususnya dari sudut pandang kabin (*cockpit/windshield view*).
* **Bukti Pendukung dari Literatur:**
  * *Sielemann et al. (2025)* membuktikan secara kuantitatif bahwa model yang dilatih pada GTSRB nyata mengalami penurunan akurasi hingga **18.4%** saat diuji pada citra sintetis kembarannya (*Synset Signset Germany*) akibat perbedaan mikro-tekstur, pencahayaan matematis, dan saturasi warna grafis 3D.
  * *Marcomini & Cunha (2025)* membuktikan citra ETS2 valid secara statistik untuk melatih model deteksi objek visual, namun pengujiannya hanya berfokus pada deteksi gandar truk dari sudut pandang pinggir jalan (*roadside view*), bukan rambu lalu lintas dari balik kaca kabin truk (*in-cabin perspective*) yang terdistorsi oleh refleksi kaca, wiper, dan cuaca dinamis game.
  * Belum ada penelitian yang menguji perilaku **Temperature Scaling** (kalibrasi probabilitas) saat model menghadapi domain shift dari foto nyata Jerman ke render ETS2.
* **Skor Evaluasi:**
  * **Novelty:** **4.0 / 5.0** (Studi empiris pertama domain gap GTSRB pada perspektif kabin simulator ETS2).
  * **Feasibility:** **4.5 / 5.0** (Data uji dapat direkam langsung dari ETS2 menggunakan screen capture).

---

### Gap 3: Trade-off Jendela *Temporal Debouncing* terhadap Keselamatan Kontrol Longitudinal
* **Deskripsi Gap:** Belum ada formulasi matematis dan evaluasi empiris tentang bagaimana panjang jendela filtrasi temporal (*temporal voting window*) mempengaruhi dinamika pengereman kendaraan (latensi respon vs risiko salah deteksi sesaat).
* **Bukti Pendukung dari Literatur:**
  * *Lazar et al. (2026)* membuktikan bahwa rambu mengalami lonjakan pembesaran skala (*perspective scale acceleration*) saat jarak $<25\text{ meter}$, memicu fluktuasi deteksi sesaat.
  * *Urbina-Dominguez et al. (2026)* menunjukkan bahwa voting konsistensi 3–5 frame memangkas alarm palsu hingga 73%, tetapi mereka hanya mengevaluasi audio alert tanpa dampak fisik aktuator.
  * Pada loop tertutup aktuasi: jika jendela debouncing terlalu pendek ($k=1$ frame), gangguan visual sesaat (bayangan pohon/tiang listrik) memicu pengereman mendadak yang membahayakan; jika terlalu panjang ($k \ge 7$ frame), respon pengereman terlambat sehingga truk melanggar batas kecepatan zona baru (*speed limit overshoot*).
* **Skor Evaluasi:**
  * **Novelty:** **4.5 / 5.0** (Formulasi trade-off temporal filtering pada closed-loop control).
  * **Feasibility:** **5.0 / 5.0** (Dapat dievaluasi dengan memvariasikan parameter $k$ pada rute uji yang sama di ETS2).

---

### Gap 4: Anggaran Latensi *Sensing-to-Actuation* pada Arsitektur Simulator-in-the-Loop Berbagi GPU (Laptop RTX 3050)
* **Deskripsi Gap:** Riset sistem otonom biasanya menggunakan workstation multi-GPU (A100, RTX 4090, Jetson AGX). Sangat sedikit literatur yang mengevaluasi pipeline ADAS eksternal yang harus berbagi VRAM dan komputasi GPU dengan game simulasi 3D beresolusi tinggi pada GPU entry-level laptop.
* **Bukti Pendukung dari Literatur:**
  * *Weng & Yun (2026)* membuktikan bahwa latensi sensing-to-actuation $>100\text{ ms}$ memicu osilasi berbahaya dan kegagalan keselamatan; sistem membutuhkan latensi total $\le 50\text{ ms}$.
  * *Chen et al. (2022)* (Openpilot) menunjukkan sistem L2 dapat berjalan di single-device, namun diuji pada prosesor perangkat terpisah (*dedicated SoC*), bukan sistem di mana game simulator grafis berat berjalan pada GPU yang sama.
* **Skor Evaluasi:**
  * **Novelty:** **3.5 / 5.0** (Fokus pada rekayasa sistem dan efisiensi edge deployment).
  * **Feasibility:** **4.5 / 5.0** (Sangat relevan dengan spesifikasi nyata laptop pengguna).

---

## 2. Analisis Kebaruan Ide: "ETS2 + GTSRB + Speed Adaptation Berbasis Rambu"

### Apakah Ide Ini Sudah Pernah Dilakukan di Literatur Ilmiah?
**Belum pernah ada paper ilmiah peer-reviewed yang mempublikasikan kombinasi sistematis ini.**

* **Di Dunia Akademik Formal:**
  * Sebagian besar riset simulator otonom menggunakan **CARLA** (*Dosovitskiy 2017, Al-Hindawi 2024, Liang 2024, Weng 2026*).
  * ETS2 diakui dalam survei *Hu et al. (2023)* dan studi *Marcomini & Cunha (2025)* sebagai simulator dengan fotorealisme tinggi dan jaringan jalan raya Eropa terlengkap, tetapi **belum ada publikasi yang mengintegrasikan model GTSRB ke dalam loop kontrol longitudinal ETS2 berbasis computer vision**.
* **Di Komunitas Open-Source / Modding:**
  * Proyek seperti *ETS2LA (Euro Truck Simulator 2 Lane Assist)* atau *Europilot* fokus pada kendali lateral (kemudi/lane keeping) atau mengambil data batas kecepatan **langsung dari GPS Telemetry internal game** (*cheating/ground-truth bypass* tanpa computer vision).
  * Komunitas tidak melakukan evaluasi ilmiah: tidak ada kuantifikasi domain gap, tidak ada kalibrasi probabilitas ECE, dan tidak ada evaluasi trade-off overshoot kecepatan vs latensi.

### Poin Diferensiasi Ilmiah Proyek Kita:
1. **Persepsi Murni Berbasis Visi (No GPS Cheating):** Batas kecepatan ditentukan secara murni dari hasil pembacaan kamera (*monocular screen capture*) menggunakan model GTSRB terkalibrasi, sedangkan Telemetry ETS2 hanya digunakan sebagai speedometer aktual (seperti halnya sensor roda pada mobil nyata).
2. **Karakterisasi Sim-to-Real Domain Gap:** Menganalisis bagaimana bobot model GTSRB (foto riil Jerman) merespons grafis render ETS2 pada berbagai cuaca (cerah, hujan, kabut).
3. **Analisis Sensitivitas Debouncing Terhadap Dinamika Truk:** Menjadi studi pertama yang mengukur dampak panjang jendela voting temporal ($k$-frame) terhadap kenyamanan berkendara (*jerk*), keterlambatan pengereman (*braking delay*), dan kepatuhan rambu (*speed compliance*).

---

## 3. Tiga Kandidat Arah Penelitian

Berikut 3 alternatif rumusan arah penelitian yang dapat dipilih:

---

### Kandidat Arah 1 (Rekomendasi Utama)
> **"Integrasi Closed-Loop ADAS Speed Limit Adaptation pada Euro Truck Simulator 2: Investigasi Pengaruh Temporal Debouncing dan Kalibrasi Model terhadap Stabilitas Kontrol Longitudinal"**

* **Fokus Utama:**
  Membangun sistem simulator-in-the-loop tertutup lengkap. Meneliti bagaimana variasi panjang jendela filtrasi temporal ($k=1, 3, 5, 7$ frame) dan threshold keyakinan terkalibrasi (*Temperature Scaling*) mempengaruhi perilaku pengereman fisik truk, *speed overshoot*, dan latensi respon saat transisi batas kecepatan rambu.
* **Rumusan Masalah:**
  1. Bagaimana pengaruh panjang jendela *temporal debouncing* terhadap tingkat kesalahan deteksi sesaat (*false trigger rate*) dan keterlambatan respon pengereman (*actuation delay*) truk saat mendeteksi rambu baru?
  2. Apakah penerapan *Temperature Scaling* pasca-latih pada ResNet18 mampu mencegah aktivasi pengereman keliru akibat *overconfidence* pada citra rambu berkualitas rendah di ETS2?
  3. Berapa parameter PID longitudinal optimal yang mampu meminimalkan *speed overshoot* dan osilasi throttle pada truk bermuatan di ETS2?
* **Hipotesis Teruji:**
  * $H_1$: Jendela debouncing $k=3$ frame menghasilkan trade-off optimal antara reduksi *false trigger* ($>70\%$) dan jarak pengereman yang aman ($<15\text{ m}$ sebelum rambu).
  * $H_2$: Model ResNet18 terkalibrasi ($T=0.566$) menghasilkan penurunan intervensi pengereman salah sebesar $>50\%$ dibandingkan model tanpa kalibrasi ($T=1.0$).
* **Metrik Evaluasi:**
  * *Persepsi:* Detection Rate (%), False Positive Rate (%), Expected Calibration Error (ECE).
  * *Kontrol & Dinamika Kendaraan:* Speed Overshoot (km/jam), Time-to-Settle (detik), Maximum Deceleration ($m/s^2$), End-to-End Control Latency (ms).
* **Risiko & Mitigasi:**
  * *Risiko:* Rambu terlewat karena truk melaju kencang di ETS2.
  * *Mitigasi:* ROI crop dinamis di sisi kanan jalan dengan frekuensi capture $\ge 30\text{ FPS}$.
* **Skor Kelayakan & Kebaruan:**
  * **Novelty:** **4.8 / 5.0**
  * **Feasibility (RTX 3050):** **5.0 / 5.0**

---

### Kandidat Arah 2
> **"Analisis dan Mitigasi Domain Gap (Real-to-Sim) Model Klasifikasi Rambu GTSRB pada Perspektif Kabin Simulator Euro Truck Simulator 2"**

* **Fokus Utama:**
  Berfokus mendalam pada sisi *computer vision*: mengukur degradasi akurasi ResNet18 GTSRB saat menerima frame rambu ETS2 pada berbagai variasi cuaca (siang cerah, hujan lebat, kabut, malam hari) dan merancang pipeline pra-pemrosesan adaptif (CLAHE + normalisasi kontras) untuk memulihkan akurasi tanpa melatih ulang seluruh model.
* **Rumusan Masalah:**
  1. Seberapa besar penurunan akurasi (*cross-domain accuracy drop*) model ResNet18 GTSRB saat diuji pada rambu lalu lintas hasil render game ETS2?
  2. Apakah teknik pra-pemrosesan kontras adaptif (CLAHE) efektif memitigasi domain gap visual antara foto dunia nyata Jerman dan render grafis ETS2 pada kondisi cuaca buruk?
* **Hipotesis Teruji:**
  * $H_1$: Model GTSRB mengalami *accuracy drop* $\ge 15\%$ pada frame ETS2 akibat perbedaan tekstur grafis dan pencahayaan artifisial.
  * $H_2$: Penerapan CLAHE adaptif mampu memulihkan akurasi sebesar $\ge 8\%$ pada skenario hujan dan senja di ETS2 dengan overhead komputasi $<2\text{ ms}$.
* **Metrik Evaluasi:**
  * Top-1 Accuracy pada frame ETS2 teranotasi, Macro F1-Score, Cross-Domain Confusion Matrix, Latensi pra-pemrosesan (ms).
* **Risiko & Mitigasi:**
  * *Risiko:* Memerlukan anotasi manual beberapa ratus crop rambu dari rekaman ETS2 sebagai ground-truth evaluasi.
  * *Mitigasi:* Menggunakan skrip semi-otomatis crop koordinat rambu dari rekaman sekuensial.
* **Skor Kelayakan & Kebaruan:**
  * **Novelty:** **4.0 / 5.0**
  * **Feasibility (RTX 3050):** **4.5 / 5.0**

---

### Kandidat Arah 3
> **"Optimasi Arsitektur Multi-Threading dan Latensi Sensing-to-Actuation Sistem ADAS Eksternal pada Perangkat Komputasi Terbatas"**

* **Fokus Utama:**
  Berfokus pada rekayasa performa sistem (*software engineering & real-time cyber-physical systems*): merancang arsitektur multi-threaded asinkron (kamera grab thread, YOLO detection thread, ResNet ONNX inference thread, PID telemetry thread) untuk menjamin latensi sensing-to-actuation stabil di bawah $30\text{ ms}$ saat GPU RTX 3050 berbagi beban dengan rendering game ETS2.
* **Rumusan Masalah:**
  1. Bagaimana perbandingan latensi end-to-end dan pemanfaatan VRAM antara pipeline eksekusi sekuensial (*synchronous*) versus arsitektur *producer-consumer multi-threaded* saat GPU terbebani game ETS2?
  2. Bagaimana trade-off antara frekuensi inferensi model visi dan stabilitas pengereman longitudinal pada batas komputasi laptop RTX 3050?
* **Hipotesis Teruji:**
  * $H_1$: Arsitektur asinkron berbasis antrian (*thread-safe queue*) mampu menurunkan latensi loop kontrol sebesar $\ge 40\%$ dibandingkan pipeline sekuensial tanpa meningkatkan konsumsi VRAM secara signifikan.
* **Metrik Evaluasi:**
  * End-to-end Latency (ms), Frame Dropping Rate (%), GPU/VRAM Utilization (%), CPU Usage (%).
* **Risiko & Mitigasi:**
  * *Risiko:* Kompleksitas race-condition pada antrian frame dan data telemetri.
  * *Mitigasi:* Penggunaan ring buffer thread-safe dengan *drop-oldest policy*.
* **Skor Kelayakan & Kebaruan:**
  * **Novelty:** **3.8 / 5.0**
  * **Feasibility (RTX 3050):** **4.8 / 5.0**

---

## 4. Rekomendasi Final & Rencana Integrasi

### Rekomendasi: **Kandidat Arah 1**
**Alasan:**
1. **Holistik & Bernilai Ilmiah Tinggi:** Arah 1 mencakup seluruh rantai sistem ADAS otonom: dari visi komputer (GTSRB), logika memori temporal (debouncing), hingga dinamika kendaraan nyata (PID longitudinal di ETS2).
2. **Menjawab Permintaan Awal Anda:** Langsung merealisasikan visi Anda: *"menyesuaikan kecepatan truk dengan rambu batas kecepatan sampai rambu berikutnya di simulator ETS2"*.
3. **Mengintegrasikan Arah 2 & 3 sebagai Sub-Komponen:**
   * Elemen mitigasi domain gap dari Arah 2 (CLAHE + normalisasi) otomatis dipakai pada modul pra-pemrosesan.
   * Efisiensi multi-threading dari Arah 3 otomatis diterapkan pada desain software agar game ETS2 tetap berjalan lancar di 60 FPS pada RTX 3050.
