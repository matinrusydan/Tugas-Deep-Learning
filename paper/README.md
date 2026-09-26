# Paper IEEE — Mini Project Deep Learning

Paper ilmiah format **IEEE Conference** untuk mini project klasifikasi rambu
lalu lintas (GTSRB).

## Berkas

| Berkas | Keterangan |
|--------|------------|
| `main.tex` | Sumber LaTeX utama (IEEEtran, conference mode) |
| `IEEE_FORMAT_SPEC.md` | Spesifikasi lengkap format template IEEE |
| `figures/` | Gambar hasil eksperimen (grafik, confusion matrix, dll) |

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
8. **Referensi** — 8 referensi IEEE (7 di antaranya ≤5 tahun terakhir)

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

## Daftar Referensi (≤5 tahun terakhir, terverifikasi via Crossref)

1. S. Fan, WCMEIM 2021 — GTSRB multi-layer CNN
2. G. Yildiz & B. Dizdaroglu, IISEC 2021 — CNN color space
3. C. Yadav & B. S. Reniwal, IEEE Access 2025 — Spiking CNN untuk TSR
4. K. R. M. Fernando & C. P. Tsokos, IEEE TNNLS 2022 — Imbalance & kalibrasi
5. L. Frenkel & J. Goldberger, EUSIPCO 2022 — Temperature scaling
6. W. Ge et al., IJCNN 2024 — Kalibrasi confidence ranking
7. C. Wang et al., Scientific Reports 2024 — ResNet + transfer learning
8. J. Stallkamp et al., Neural Networks 2012 — GTSRB (paper fondasi)

> Semua DOI telah diverifikasi keberadaannya (bukan referensi fiktif).

## Hasil Utama yang Dilaporkan

- Akurasi data uji: **98,99%** (Weighted Sampler)
- Macro F1: **0,9820**
- ECE turun **95,12%** setelah temperature scaling (0,0954 → 0,0047)
