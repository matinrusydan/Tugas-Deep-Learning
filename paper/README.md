# Paper IEEE — Mini Project Deep Learning

Paper ilmiah format **IEEE Conference** untuk mini project klasifikasi rambu
lalu lintas (GTSRB).

## Berkas

| Berkas | Keterangan |
|--------|------------|
| `main.tex` | Sumber LaTeX utama (IEEEtran V1.8b, conference mode) |
| `main.pdf` | **PDF hasil compile LaTeX** (format IEEE asli, 2 kolom) |
| `main.docx` | **DOCX format IEEE** (2 kolom, heading I/II/III, caption italic) |
| `main_from_docx.pdf` | PDF alternatif (render dari DOCX via Word) |
| `IEEEtran.cls` | Kelas LaTeX IEEE resmi |
| `conference-template-a4.docx` | Template IEEE Word (referensi) |
| `build.ps1` | **Script build otomatis** (LaTeX → PDF + DOCX) |
| `build_docx.py` | Terapkan styles+numbering IEEE ke DOCX (pandoc) |
| `polish_docx.py` | Perapian DOCX (font Times, margin) |
| `build_docx_jalurA.py` | Alternatif: inject styles template IEEE (arsip) |
| `inspect_*.py` | Skrip inspeksi style/numbering (arsip) |
| `IEEE_FORMAT_SPEC.md` | Spesifikasi lengkap format template IEEE |
| `figures/` | Gambar hasil eksperimen (grafik, confusion matrix, dll) |
| `references/` | 8 PDF referensi lengkap (open access, dapat diunduh) |

## Cara Build (Otomatis)

Jalankan dari folder `paper/`:
```powershell
powershell -ExecutionPolicy Bypass -File build.ps1
```
Menghasilkan `main.pdf`, `main.docx`, dan `main_from_docx.pdf` sekaligus.
**Prasyarat:** MiKTeX (pdflatex), Pandoc, Microsoft Word, Python
(`python-docx` + `pywin32`).

### Detail DOCX (`main.docx`)
`build_docx.py` membangun styles + numbering IEEE dalam format **OOXML
Transitional** (kompatibel Word) lalu menyuntikkannya ke DOCX pandoc:
- **Heading1**: small caps, numbering I/II/III (center), Times 10pt
- **Heading2**: italic, numbering A/B/C
- **Heading3**: numbering 1/2/3
- **Caption** gambar/tabel: italic 8pt
- **Body**: Times 10pt, justified
- Layout **A4**, margin IEEE, **2 kolom

## Cara Kompilasi Manual

### PDF dari LaTeX (paling rapi — format IEEE asli)
```powershell
pdflatex main.tex
pdflatex main.tex   # ulangi untuk referensi silang
```

### DOCX dari LaTeX (untuk diedit di Word)
```powershell
pandoc main.tex -f latex -t docx -o main.docx --resource-path=figures
python polish_docx.py main.docx
```

### Overleaf (tanpa install)
Unggah `main.tex`, `IEEEtran.cls`, dan folder `figures/` ke Overleaf.

> **Catatan:** `main.pdf` (dari LaTeX) adalah versi **paling rapi** dengan format
> IEEE dua kolom asli. `main.docx` disediakan untuk keperluan pengeditan di Word.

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
