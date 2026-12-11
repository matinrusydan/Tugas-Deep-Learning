# Team-Based 1 Assignment — Deep Learning Mini Project

**Topik:** Traffic Sign Classification menggunakan GTSRB (German Traffic Sign Recognition Benchmark)
**Mata Kuliah:** Deep Learning
**Anggota Kelompok:**
- Matin Rusydan (237006030)
- Amelia Dwi Ningsih (237006015)

---

## 1. Deskripsi Singkat

Mini project ini membangun model **Deep Learning** untuk mengklasifikasikan rambu lalu lintas
ke dalam **43 kelas** menggunakan dataset **GTSRB**. Fokus pengerjaan adalah tahap
**modelling dan evaluasi** (sesuai ketentuan tugas), meliputi:

- Preprocessing & augmentasi data
- Perancangan arsitektur CNN (baseline) dan transfer learning (ResNet18)
- Tuning hyperparameter (learning rate, batch size, dropout, optimizer)
- Penanganan overfitting/underfitting
- Penanganan **class imbalance** (weighted sampler, weighted loss, focal loss)
- **Kalibrasi** kepercayaan (mengatasi *overconfidence*) dengan temperature scaling
- Evaluasi dengan metrik standar: **Accuracy, Precision, Recall, F1-Score, Confusion Matrix**
- **Pengembangan**: simulasi *autopilot* (kecepatan menyesuaikan rambu)

## 2. Dataset

| Item | Keterangan |
|------|------------|
| Nama | GTSRB — German Traffic Sign Recognition Benchmark |
| Jumlah kelas | 43 |
| Ukuran | 39.209 citra latih · 12.630 citra uji |
| Format | Citra RGB, ukuran bervariasi (di-crop ROI lalu resize 64×64) |
| Link | https://www.kaggle.com/datasets/meowmeowmeowmeowmeow/gtsrb-german-traffic-sign |

### Cara mengunduh dataset
1. Buat API token Kaggle: https://www.kaggle.com/settings → **Create New Token**
2. Simpan token ke `C:\Users\<user>\.kaggle\` (`access_token` atau `kaggle.json`)
3. Unduh via Kaggle API:
   ```powershell
   kaggle datasets download -d meowmeowmeowmeowmeow/gtsrb-german-traffic-sign -p data
   ```
   Lalu ekstrak ZIP ke folder `data/`.

## 3. Struktur Proyek

```
TUGAS Deep Learning/
├── data/                     # Dataset GTSRB (tidak di-commit)
├── models/                   # Bobot model tersimpan (.pth, tidak di-commit)
├── notebooks/
│   └── gtsrb_classification.ipynb   # EDA dan arsip eksperimen; ringkasan hasil P5 tersimpan
├── outputs/                  # Plot, metrik, laporan hasil (di-commit)
├── paper/                    # Paper format IEEE (LaTeX + PDF + DOCX)
│   ├── main.tex
│   ├── main.pdf              # PDF hasil compile LaTeX
│   ├── main.docx             # DOCX format IEEE
│   ├── build.ps1             # Script build otomatis
│   ├── build_docx.py         # Script styles+numbering IEEE untuk DOCX
│   ├── figures/              # Gambar untuk paper
│   └── references/           # 8 PDF referensi (open access)
├── src/
│   └── gtsrb_dataset.py      # Modul Dataset, transform, model, training & kalibrasi
├── requirements.txt
├── .gitignore
└── README.md
```

> **Catatan:** Dataset, modul Python, dan fungsi training diletakkan di `src/gtsrb_dataset.py`
> (bukan di dalam notebook) agar `DataLoader(num_workers>1)` dapat bekerja di Windows + Jupyter.
> Worker multiprocessing perlu mengimpor kelas `Dataset` dari sebuah modul, bukan dari `__main__`.

## 4. Environment & Setup

- **Python:** 3.13.x
- **Framework:** PyTorch 2.12 (CUDA 12.6)
- **Virtual environment:** `.venv` lokal proyek (`c:\laragon\www\TUGAS Deep Learning\.venv`)
- **GPU:** NVIDIA RTX 3050 Laptop (4 GB VRAM)
- **Jupyter kernel:** `Python 3.13 (.venv CUDA - GTSRB)` (nama internal: `gtsrb-venv313`)

### Setup Lingkungan Proyek (.venv)

```powershell
# 1. Buat virtual environment lokal proyek (bila belum ada):
python -m venv .venv

# 2. Aktifkan venv lokal proyek:
.\.venv\Scripts\Activate.ps1

# 3. Install dependensi utama:
pip install -r requirements.txt

# 4. Verifikasi GPU PyTorch:
python -c "import torch; print('CUDA Available:', torch.cuda.is_available())"
```

### Panduan Instalasi Driver Aktuator Virtual Gamepad (ViGEmBus & vgamepad)

Modul aktuator ADAS (`src/actuator.py`) mengendalikan pedal gas dan rem simulator Euro Truck Simulator 2 via emulasi USB controller Xbox 360 virtual menggunakan pustaka `vgamepad`:

1. **Instal Driver Kernel ViGEmBus (Wajib Sistem Windows):**
   * Unduh installer resmi ViGEmBus:  
     `https://github.com/nefarius/ViGEmBus/releases/latest` (misal: `ViGEmBus_Setup_1.22.0.exe`).
   * Jalankan installer hingga selesai. *(Catatan: Driver ini beroperasi di level kernel Windows dan memungkinkan sistem membuat controller Xbox 360 virtual)*.
2. **Instalasi Paket Python `vgamepad` ke `.venv`:**
   * Pastikan `.venv` lokal telah aktif, lalu jalankan:
     ```powershell
     pip install vgamepad
     ```
   * *Catatan:* Bila installer ViGEmBus sudah terpasang di Windows, pustaka `vgamepad` langsung mendeteksi driver tanpa hambatan.
3. **Verifikasi Aktuator Virtual:**
   ```powershell
   python -c "import vgamepad as vg; pad = vg.VX360Gamepad(); print('[OK] ViGEmBus & vgamepad siap digunakan')"
   ```

## 5. Alur Eksperimen

1. **EDA** — distribusi kelas, contoh citra, analisis ukuran gambar & ROI
2. **Preprocessing** — crop ROI, resize 64×64, normalisasi ImageNet, stratified train/val split
3. **Augmentasi** — rotation, color jitter, random affine
4. **Baseline CNN** — arsitektur sederhana (from scratch)
5. **Transfer Learning** — ResNet18 pretrained (fine-tuning penuh)
6. **Training** — mixed precision (AMP), LR scheduler, early stopping, penyimpanan model terbaik
7. **Hyperparameter Tuning** — learning rate, optimizer (Adam/SGD), dropout
8. **Evaluasi** — Accuracy, Precision, Recall, F1, Confusion Matrix, kurva training
9. **Analisis** — overfitting/underfitting, distribusi confidence, prediksi salah
10. **Pengembangan** — simulasi *autopilot* (kecepatan menyesuaikan rambu)
11. **Penanganan Class Imbalance** — Weighted Loss, Weighted Sampler, Focal Loss (dibandingkan)
12. **Kalibrasi & Overconfidence** — Label Smoothing + Temperature Scaling, diukur dengan ECE

## 6. Hasil

### 6.1 Model Klasifikasi (ResNet18 Transfer Learning)

| Metrik | Nilai |
|--------|-------|
| Accuracy | **0.9847** |
| Precision (macro) | 0.9737 |
| Recall (macro) | 0.9734 |
| F1-Score (macro) | 0.9724 |
| F1-Score (weighted) | 0.9846 |

*Evaluasi pada data test GTSRB (12.630 citra, 43 kelas).*

### 6.2 Penanganan Class Imbalance

Perbandingan metode (data test). **Weighted Random Sampler** memberi macro-F1 terbaik.

| Metode | Accuracy | Macro F1 |
|--------|----------|----------|
| **Weighted Sampler** | **0.9899** | **0.9820** |
| Sampler + Weighted Loss | 0.9855 | 0.9747 |
| Baseline (tanpa handling) | 0.9847 | 0.9724 |
| Focal Loss (γ=2) | 0.9778 | 0.9682 |
| Weighted Loss | 0.9850 | 0.9660 |

### 6.3 Kalibrasi (mengatasi Overconfidence)

**Temperature Scaling** menurunkan Expected Calibration Error (ECE) secara signifikan:

| Metrik | Sebelum | Sesudah |
|--------|---------|---------|
| ECE | 0.0954 | **0.0047** |
| Perbaikan | — | **↓ 95.12%** |

Temperature optimal T = 0.566 (dicari pada validation set).

### 6.4 Efisiensi GPU

Optimasi data loading (`num_workers=4` + modul Dataset terpisah) meningkatkan
utilisasi GPU dan kecepatan training:

| Konfigurasi | Waktu/epoch | GPU Util. |
|-------------|-------------|-----------|
| `num_workers=0` | ~62 s | 1–40% |
| `num_workers=4` | ~19 s | ~97% |

## 7. Paper

Paper ilmiah format **IEEE Conference** tersedia di folder `paper/`:

- `paper/main.pdf` — PDF hasil compile LaTeX (format IEEE asli, 2 kolom)
- `paper/main.docx` — DOCX format IEEE (heading I/II/III, caption italic, 2 kolom)
- `paper/main.tex` — sumber LaTeX (IEEEtran)
- 8 referensi **open access** (arXiv) dapat diunduh di `paper/references/`

Build ulang paper (PDF + DOCX) dengan satu perintah:
```powershell
powershell -ExecutionPolicy Bypass -File paper\build.ps1
```

## 8. Deliverables

- [x] Notebook EDA, eksperimen historis, dan ringkasan hasil P5 (`notebooks/gtsrb_classification.ipynb`)
- [x] Modul pendukung (`src/gtsrb_dataset.py`)
- [x] Model terlatih (`models/`)
- [x] Plot & metrik evaluasi (`outputs/`)
- [x] Paper format IEEE (`paper/` — LaTeX, PDF, DOCX)
- [ ] Slide presentasi

## 9. Referensi

1. U. Alsiyeu & Z. Duisebekov — *Enhancing Traffic Sign Recognition with Tailored Data Augmentation* (arXiv:2406.03576), 2024.
2. A. Farzipour et al. — *Traffic Sign Recognition Using Local Vision Transformer* (arXiv:2311.06651), 2023.
3. A. Sielemann et al. — *Synset Signset Germany* (arXiv:2512.05936), 2025.
4. S. Kuros & T. Kryjak — *Traffic Sign Classification Using Deep and Quantum Neural Networks* (arXiv:2209.15251), 2022.
5. L. Vieira — *Comparing Performance of Preprocessing Techniques for TSR* (arXiv:2504.09424), 2025.
6. L. N. Smith — *Cyclical Focal Loss* (arXiv:2202.08978), 2022.
7. V. Komisarenko & M. Kull — *Improving Calibration by Relating Focal Loss, Temperature Scaling* (arXiv:2408.11598), 2024.
8. F. Küppers et al. — *Bayesian Confidence Calibration* (arXiv:2109.10092), 2021.

- IEEE Conference Templates: https://www.ieee.org/conferences/publishing/templates
