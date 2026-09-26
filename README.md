# Team-Based 1 Assignment — Deep Learning Mini Project

**Topik:** Traffic Sign Classification menggunakan GTSRB (German Traffic Sign Recognition Benchmark)
**Mata Kuliah:** Deep Learning
**Anggota:** Matin Rusydan (237006030) — *[tambahkan anggota lain bila ada]*

---

## 1. Deskripsi Singkat

Mini project ini membangun model **Deep Learning** untuk mengklasifikasikan rambu lalu lintas
ke dalam **43 kelas** menggunakan dataset **GTSRB**. Fokus pengerjaan adalah tahap
**modelling dan evaluasi** (sesuai ketentuan tugas), meliputi:

- Preprocessing & augmentasi data
- Perancangan arsitektur CNN (baseline) dan transfer learning (ResNet/EfficientNet)
- Tuning hyperparameter (learning rate, batch size, dropout)
- Penanganan overfitting/underfitting
- Evaluasi dengan metrik standar: **Accuracy, Precision, Recall, F1-Score, Confusion Matrix**

## 2. Dataset

| Item | Keterangan |
|------|------------|
| Nama | GTSRB — German Traffic Sign Recognition Benchmark |
| Jumlah kelas | 43 |
| Format | Citra RGB, ukuran bervariasi (di-resize saat preprocessing) |
| Link | https://www.kaggle.com/datasets/meowmeowmeowmeowmeow/gtsrb-german-traffic-sign |

### Cara mengunduh dataset
1. Buat API token Kaggle: https://www.kaggle.com/settings → **Create New Token**
2. Simpan `kaggle.json` ke `C:\Users\<user>\.kaggle\kaggle.json`
3. Unduh via notebook (sel *Data Acquisition*) atau manual lalu letakkan di folder `data/`.

## 3. Struktur Proyek

```
TUGAS Deep Learning/
├── data/                     # Dataset GTSRB (tidak di-commit)
├── models/                   # Bobot model tersimpan (.pth, tidak di-commit)
├── notebooks/
│   └── gtsrb_classification.ipynb   # Notebook utama (EDA → modelling → evaluasi)
├── outputs/                  # Plot, metrik, laporan hasil (tidak di-commit)
├── paper/                    # Draft paper format IEEE
├── src/
│   └── gtsrb_dataset.py      # Modul Dataset, transform, model, training utils
├── requirements.txt
├── .gitignore
└── README.md
```

> **Catatan:** Dataset, modul Python, dan fungsi training diletakkan di `src/gtsrb_dataset.py`
> (bukan di dalam notebook) agar `DataLoader(num_workers>1)` dapat bekerja di Windows + Jupyter.
> Worker multiprocessing perlu mengimpor kelas `Dataset` dari sebuah modul, bukan dari `__main__`.

## 4. Environment

- **Python:** 3.13.x
- **Framework:** PyTorch (CUDA 12.6)
- **Virtual environment:** `C:\laragon\www\NLP Version 2\.venv`
- **GPU:** NVIDIA RTX 3050 Laptop (4 GB VRAM)

### Setup

```powershell
# Aktifkan venv
& "C:\laragon\www\NLP Version 2\.venv\Scripts\Activate.ps1"

# Install dependensi
pip install -r requirements.txt

# Verifikasi GPU
python -c "import torch; print(torch.cuda.is_available())"
```

## 5. Alur Eksperimen

1. **EDA** — distribusi kelas, contoh citra, analisis ukuran gambar & ROI
2. **Preprocessing** — crop ROI, resize 64×64, normalisasi ImageNet, stratified train/val split
3. **Augmentasi** — rotation, color jitter, random affine/translate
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

## 7. Deliverables

- [x] Notebook eksperimen lengkap (`notebooks/gtsrb_classification.ipynb`)
- [x] Modul pendukung (`src/gtsrb_dataset.py`)
- [x] Model terlatih (`models/`)
- [x] Plot & metrik evaluasi (`outputs/`)
- [ ] Paper format IEEE (`paper/`)
- [ ] Slide presentasi

## 8. Referensi

- Stallkamp, J., Schlipsing, M., Salmen, J., & Igel, C. (2011). *The German Traffic Sign Recognition Benchmark: A multi-class classification competition*. IJCNN.
- IEEE Conference Templates: https://www.ieee.org/conferences/publishing/templates
