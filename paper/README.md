# Paper IEEE — Mini Project Deep Learning

Paper ilmiah format **IEEE Conference** untuk mini project klasifikasi rambu
lalu lintas (GTSRB).

## Berkas

| Berkas | Keterangan |
|--------|------------|
| `main.tex` | Sumber LaTeX utama (IEEEtran, conference mode) |
| `IEEE_FORMAT_SPEC.md` | Spesifikasi lengkap format template IEEE |
| `figures/` | Gambar hasil eksperimen (grafik, confusion matrix, dll) |
| `references/` | 8 PDF referensi lengkap (open access, dapat diunduh) |

## Cara Kompilasi

### Opsi 1 — LaTeX lokal (TeX Live / MiKTeX)
```bash
pdflatex main.tex
pdflatex main.tex   # ulangi untuk referensi silang
```

### Opsi 2 — Overleaf (tanpa install)
1. Buat proyek baru di https://overleaf.com
2. Unggah `main.tex` dan folder `figures/`
3. Compile (otomatis)

## Struktur Paper

1. **Abstract** + Index Terms
2. **I. Pendahuluan** — latar belakang, tujuan, kontribusi
3. **II. Studi Literatur** — TSR, transfer learning, imbalance & kalibrasi
4. **III. Dataset dan Metodologi** — GTSRB, preprocessing, arsitektur,
   penanganan imbalance, kalibrasi, metrik (8 persamaan matematis LaTeX)
5. **IV. Hasil dan Pembahasan** — 4 tabel + 7 gambar dengan caption
6. **V. Kesimpulan**
7. **Ucapan Terima Kasih**
8. **Referensi** — 8 referensi IEEE (semua ≤5 tahun terakhir, PDF tersedia)

## Persamaan Matematis (LaTeX)

| No. | Label | Isi |
|-----|-------|-----|
| (1) | `eq:weight` | Bobot kelas (inverse frequency) |
| (2) | `eq:wce` | Weighted Cross-Entropy Loss |
| (3) | `eq:focal` | Focal Loss |
| (4) | `eq:ls` | Label Smoothing |
| (5) | `eq:temp` | Temperature Scaling |
| (6) | `eq:topt` | Optimasi temperature optimal |
| (7) | `eq:f1` | Macro F1-Score |
| (8) | `eq:ece` | Expected Calibration Error |

## Daftar Referensi (≤5 tahun terakhir, semua PDF tersedia/dapat diunduh)

Seluruh referensi menggunakan arXiv (open access) sehingga **dapat diunduh
bebas**. PDF lengkap tersedia di folder `references/`.

| # | Sitasi | Tahun | PDF |
|---|--------|-------|-----|
| [1] | U. Alsiyeu & Z. Duisebekov — *Enhancing Traffic Sign Recognition with Tailored Data Augmentation: Addressing Class Imbalance and Instance Scarcity* (arXiv:2406.03576) | 2024 | `references/alsiyeu2024_augmentation_gtsrb_imbalance.pdf` |
| [2] | A. Farzipour et al. — *Traffic Sign Recognition Using Local Vision Transformer* (arXiv:2311.06651) | 2023 | `references/farzipour2023_local_vision_transformer.pdf` |
| [3] | A. Sielemann et al. — *Synset Signset Germany: a Synthetic Dataset for German Traffic Sign Recognition* (arXiv:2512.05936) | 2025 | `references/sielemann2025_synset_signset_germany.pdf` |
| [4] | S. Kuros & T. Kryjak — *Traffic Sign Classification Using Deep and Quantum Neural Networks* (arXiv:2209.15251) | 2022 | `references/kuros2022_deep_quantum_nn.pdf` |
| [5] | L. Vieira — *Comparing Performance of Preprocessing Techniques for Traffic Sign Recognition Using a HOG-SVM* (arXiv:2504.09424) | 2025 | `references/vieira2025_preprocessing_hogsvm.pdf` |
| [6] | L. N. Smith — *Cyclical Focal Loss* (arXiv:2202.08978) | 2022 | `references/smith2022_cyclical_focal_loss.pdf` |
| [7] | V. Komisarenko & M. Kull — *Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness* (arXiv:2408.11598) | 2024 | `references/komisarenko2024_focal_loss_temperature.pdf` |
| [8] | F. Küppers et al. — *Bayesian Confidence Calibration for Epistemic Uncertainty Modelling* (arXiv:2109.10092) | 2021 | `references/kuppers2021_bayesian_confidence_calibration.pdf` |

> Semua PDF telah diunduh dan diverifikasi valid (signature `%PDF-`).
> Semua referensi berusia ≤5 tahun dan open access.

## Hasil Utama yang Dilaporkan

- Akurasi data uji: **98,99%** (Weighted Sampler)
- Macro F1: **0,9820**
- ECE turun **95,12%** setelah temperature scaling (0,0954 → 0,0047)
