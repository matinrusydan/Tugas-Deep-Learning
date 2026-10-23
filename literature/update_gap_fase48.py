# -*- coding: utf-8 -*-

with open('literature/gap_analysis.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Update title
text = text.replace('Analisis Gap Penelitian (Research Gap Analysis) - Terkoreksi & Tervalidasi (Fase 4.7)', 'Analisis Gap Penelitian (Research Gap Analysis) - Edisi Revisi Integritas (Fase 4.8)')

# Update Gap 4 Feasibility
old_gap4_feas = """* **Feasibility:** **Tinggi** *(Arsitektur ResNet18 FP16 diestimasi ringan dengan inferensi <5 ms dan VRAM <200 MB, namun ini merupakan **hipotesis estimasi teoretis yang belum diukur secara empiris di sistem kita** saat berbagi sumber daya GPU bersama simulator ETS2)*."""

new_gap4_feas = """* **Feasibility:** **Sedang** *(dinilai ulang dari Tinggi ke Sedang sesuai rubrik terpadu: mengoptimalkan alokasi latensi sensing-to-actuation dan konsumsi VRAM pada hardware laptop RTX 3050 (4 GB VRAM) yang berbagi sumber daya dengan rendering grafis 3D aktif ETS2 melibatkan profiling CUDA, asinkronitas proses, dan manajemen throttling termal; angka latensi <5 ms dan VRAM <200 MB merupakan hipotesis desain awal yang **belum diukur secara empiris di sistem kita**)*."""

text = text.replace(old_gap4_feas, new_gap4_feas)

# Update Candidate 3 text
old_cand3 = """> **"Optimasi Efisiensi Komputasi dan Alokasi Latensi Pipeline ADAS Monokular Real-Time pada GPU Laptop Entry-Level"**

* **Fokus Utama:**
  Berfokus pada rekayasa sistem edge deployment: memetakan alokasi waktu (*latency budget breakdown*) antara proses screen capture, deteksi ROI, klasifikasi ResNet18, dan aktuasi virtual gamepad saat GPU RTX 3050 menjalankan game ETS2 pada beban grafis tinggi (60 FPS, 1080p)."""

new_cand3 = """> **"Optimasi Efisiensi Komputasi dan Alokasi Latensi Pipeline ADAS Monokular Real-Time pada GPU Laptop Entry-Level"**

* **Fokus Utama:**
  Berfokus pada rekayasa sistem edge deployment: memetakan alokasi waktu (*latency budget breakdown*) antara proses screen capture, deteksi ROI, klasifikasi ResNet18, dan aktuasi virtual gamepad saat GPU RTX 3050 menjalankan game ETS2 pada beban grafis tinggi (60 FPS, 1080p). Batas latensi $\\le 50\\text{ ms}$ dan alokasi sumber daya ditetapkan sebagai **target desain** sistem (*engineering design goal*) yang perlu diuji dan dibuktikan secara empiris, bukan kesimpulan yang telah terbukti."""

text = text.replace(old_cand3, new_cand3)

# Update Section 4 conclusion
old_concl = """## 4. Kesimpulan Rekomendasi untuk Proposal Skripsi

Berdasarkan hasil audit komprehensif literatur dan analisis kelayakan teknis:
* **Kandidat Arah 1** sangat direkomendasikan sebagai judul dan arah penelitian skripsi. Arah ini memberikan kontribusi ilmiah yang seimbang antara *computer vision* terapan (klasifikasi GTSRB + kalibrasi probabilitas) dan *sistem kontrol cyber-physical* (temporal debouncing + PID speed adaptation di ETS2).
* Seluruh pipeline diproyeksikan secara realistis dapat diselesaikan oleh satu mahasiswa S1 dalam 4–6 bulan di atas laptop NVIDIA RTX 3050 tanpa kendala memori GPU."""

new_concl = """## 4. Kesimpulan Rekomendasi untuk Proposal Skripsi

Berdasarkan hasil audit komprehensif literatur dan analisis kelayakan teknis:
* **Kandidat Arah 1** sangat direkomendasikan sebagai judul dan arah penelitian skripsi. Arah ini memberikan kontribusi ilmiah yang seimbang antara *computer vision* terapan (klasifikasi GTSRB + kalibrasi probabilitas) dan *sistem kontrol cyber-physical* (temporal debouncing + PID speed adaptation di ETS2).
* Mengenai kelayakan komputasi: meskipun inferensi ResNet18 FP16 secara teoretis ringan, performa *end-to-end*, latensi aktual per frame, dan konsumsi memori saat berbagi GPU bersama game ETS2 **belum diukur secara empiris** (akan diukur secara langsung sebagai bagian eksperimen penelitian).
* Seluruh pipeline diproyeksikan secara realistis dapat diselesaikan oleh satu mahasiswa S1 dalam rentang waktu skripsi (4–6 bulan) di atas laptop NVIDIA RTX 3050 dengan strategi target desain yang terukur."""

text = text.replace(old_concl, new_concl)

# Update Section 2 non-ETS2 closest works
old_closest = """### Karya Terdekat di Simulator Lain & Kendaraan Nyata (Tanpa Filter Tahun):
1. **CARLA TSR Closed-Loop Pipelines (misal: Codevilla et al. 2019, Prajwal et al. 2022):** Mengintegrasikan detektor rambu visual (YOLO) dengan kontroler longitudinal `VehiclePIDController` di CARLA. *Perbedaan:* CARLA menggunakan kendaraan penumpang (sedan), sensor ground-truth ideal, dan lingkungan grafis sintetis terbuka. Proyek kita menguji kendaraan berat (truk trailer) di ETS2 dengan inersia tinggi, transmisi multi-gigi, dan mengevaluasi domain gap model foto dunia nyata (GTSRB) terhadap render game.
2. **GTA V Autonomous Driving (misal: DeepDrive, VPilot / Martinez et al. 2017):** Berfokus pada kemudi lateral end-to-end dan deteksi rintangan di GTA V; tidak meneliti adaptasi batas kecepatan berbasis rambu visual GTSRB terkalibrasi.
3. **Sistem Intelligent Speed Adaptation (ISA) Nyata (misal: Vlassenroot et al. 2007, De Vos et al. 2023):** Bergantung pada peta GPS digital (*geofencing*) atau kamera komersial *black-box* (Mobileye); tidak menyajikan analisis terbuka kalibrasi ketidakpastian (*temperature scaling*) atau trade-off debouncing terhadap dinamika pengereman kendaraan berat."""

new_closest = """### Audit Karya di Simulator Lain & Kendaraan Nyata (Tanpa Filter Tahun):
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
Karya yang secara khusus mengintegrasikan pipeline pengenalan rambu batas kecepatan visual (computer vision) dengan kontrol aktuasi adaptif tertutup (*closed-loop speed adaptation*) pada kendaraan berat di ETS2 maupun simulator lain **tidak ditemukan pada penelusuran ini**."""

text = text.replace(old_closest, new_closest)

# Update repo table quotes to exact verbatim
idx_table = text.find('| **ETSAuto**')
idx_table_end = text.find('| **Europilot**')
if idx_table != -1 and idx_table_end != -1:
    new_subtable = """| **ETSAuto**<br>([`github.com/Yutong-gannis/ETSAuto`](https://github.com/Yutong-gannis/ETSAuto))<br>*(diakses 23 Okt 2026)* | **YA** | **TIDAK** | **TIDAK** | **TIDAK** | *Kutipan persis README.md:* `### Perception\\nUse yolov6 to detect objects, clrnet to detect lane\\n\\n### Control\\nUse PID and pure pursuit to control\\n\\n### Plan\\nUse finite state machine`. Tidak ada modul pengenalan rambu batas kecepatan (TSR/speed limit adaptation). |
| **ETS2LA**<br>([`github.com/ETS2LA/ETS2LA`](https://github.com/ETS2LA/ETS2LA))<br>*(diakses 23 Okt 2026)* | **YA** | **TIDAK** | **YA** | **YA** | Menggunakan model visi untuk deteksi marka jalur (*lane detection*). Mengekstrak batas kecepatan jalan langsung dari plugin telemetri SDK pada field `navigation.speedLimit`. *Kutipan persis rilis v2026.10.5159 (15 Okt 2026):* `- feat Added Speedlimit Offset settings, allowing you to offset speedlimits by a static value and percentage.` (mengatur offset pada limit telemetri navigasi GPS; tidak membaca rambu visual). |
"""
    text = text[:idx_table] + new_subtable + text[idx_table_end:]

with open('literature/gap_analysis.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated gap_analysis.md successfully.")
