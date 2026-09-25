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
├── data/            # Dataset GTSRB (tidak di-commit)
├── models/          # Bobot model tersimpan (.pth)
├── notebooks/       # Notebook eksperimen (.ipynb)
├── outputs/         # Plot, metrik, dan laporan hasil
├── paper/           # Draft paper format IEEE
├── src/             # Utilitas / skrip pendukung
├── requirements.txt # Dependensi Python
├── .gitignore
└── README.md
```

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

## 5. Rencana Eksperimen

1. **EDA** — distribusi kelas, contoh citra, analisis ukuran gambar
2. **Preprocessing** — resize, normalisasi, stratified train/val/test split
3. **Augmentasi** — random crop, rotation, color jitter, horizontal flip
4. **Baseline CNN** — arsitektur sederhana (from scratch)
5. **Transfer Learning** — ResNet18 / EfficientNet-B0 pretrained
6. **Training** — LR scheduler, early stopping, penyimpanan model terbaik
7. **Hyperparameter Tuning** — learning rate, batch size, dropout, optimizer
8. **Evaluasi** — Accuracy, Precision, Recall, F1, Confusion Matrix, kurva training
9. **Analisis** — overfitting/underfitting, visualisasi prediksi salah

## 6. Deliverables

- [ ] Notebook eksperimen lengkap (`notebooks/`)
- [ ] Model terlatih (`models/`)
- [ ] Plot & metrik evaluasi (`outputs/`)
- [ ] Paper format IEEE (`paper/`)
- [ ] Slide presentasi

## 7. Referensi

- Stallkamp, J., Schlipsing, M., Salmen, J., & Igel, C. (2011). *The German Traffic Sign Recognition Benchmark: A multi-class classification competition*. IJCNN.
- IEEE Conference Templates: https://www.ieee.org/conferences/publishing/templates
