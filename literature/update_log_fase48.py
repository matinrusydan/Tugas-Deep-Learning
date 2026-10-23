# -*- coding: utf-8 -*-

with open('LOG.md', 'r', encoding='utf-8') as f:
    log_text = f.read()

# Prepend [SUPERSEDED] banners to older sections that contained corrected claims
superseded_notices = {
    "## [2026-10-22] - FASE 1: Pencarian & Kurasi Literatur": 
    "## [2026-10-22] - FASE 1: Pencarian & Kurasi Literatur\n> [!WARNING] [SUPERSEDED - Lihat Audit Integritas Fase 4.8]\n> Sejumlah entri awal (seperti atribusi Shuo Wang pada YOLO-LLTS, pelabelan Chaman sebagai paywalled, dan daftar 25 paper tanpa 3 baseline) telah dikoreksi total pada Fase 4.8.",
    
    "## [2026-10-22] - FASE 3: Pemetaan Literatur (Literature Mapping 2021–2026)":
    "## [2026-10-22] - FASE 3: Pemetaan Literatur (Literature Mapping 2021–2026)\n> [!WARNING] [SUPERSEDED - Lihat Audit Integritas Fase 4.8]\n> Matriks awal berisi sejumlah atribusi hardware/latensi yang tidak dilaporkan oleh penulis aslinya (misal: Belgian 99.8% pada Farzipour, Automotive Grade SoC pada Lazar, dll.) serta nomor halaman pada sel tidak dilaporkan. Seluruhnya telah dikoreksi dengan bukti CSV pada Fase 4.8.",
    
    "## [2026-10-22] - FASE 4: Analisis Gap Penelitian (Research Gap Analysis)":
    "## [2026-10-22] - FASE 4: Analisis Gap Penelitian (Research Gap Analysis)\n> [!WARNING] [SUPERSEDED - Lihat Audit Integritas Fase 4.8]\n> Atribusi awal yang mengaitkan Codevilla et al., Prajwal et al., dan Martinez et al. dengan kontrol kecepatan adaptif visual serta estimasi komputasi yang belum diukur telah dikoreksi pada audit integritas Fase 4.8."
}

for old_h, new_h in superseded_notices.items():
    if old_h in log_text and "[SUPERSEDED - Lihat Audit Integritas Fase 4.8]" not in log_text:
        log_text = log_text.replace(old_h, new_h)

# FASE 4.8 Log Entry
fase48_entry = """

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
  * Satuan: $\text{m/s}$ (`float`). Negatif jika truk mundur (*reverse*).
* Batas Kecepatan Navigasi Rute:
  * Makro SDK: `#define SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit "navigation.speed_limit"`
  * Satuan: $\text{m/s}$ (`float`). Bernilai `0.0` jika zona bebas (Autobahn), negatif jika di jalur lawan arah/tidak terpetakan.
* Pemisahan Struktur Shared Memory Plugin Komunitas (`RenCloud/scs-sdk-plugin`):
  * Field: `truck_f.speed` dan `navigation.speedLimit` (pada blok memori Windows `Local\\SCSTelemetry`).

### 7. Perapian Metadata, Bib & Integrasi Baseline Historis (Poin 6)
* Tiga paper baseline disalin kembali ke `literature/metadata.csv` dan `literature/references.bib`:
  * `guo2017calibration` (`DOWNLOADED`, PDF diunduh dari arXiv:1706.04599)
  * `stallkamp2012man` (`PAYWALLED`, Elsevier Neural Networks tanpa OA legal)
  * `he2016deep` (`DOWNLOADED`, PDF diunduh dari arXiv:1512.03385)
  * Seluruhnya diberi label `tingkat_bukti: peer-reviewed (dari luar filter tahun)`.
* Citation key Ziyu Lin diperbaiki: `wang2025yolollts` $\to$ `lin2025yolollts`.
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
"""

log_text += fase48_entry

with open('LOG.md', 'w', encoding='utf-8') as f:
    f.write(log_text)

print("Updated LOG.md successfully.")
