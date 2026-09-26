# Spesifikasi Format Template IEEE (Conference)

Dokumen ini merangkum spesifikasi format resmi template **IEEE Conference**
(`\documentclass[conference]{IEEEtran}`) yang digunakan pada `main.tex`.

## 1. Ukuran Halaman & Margin
| Parameter | Nilai |
|-----------|-------|
| Ukuran halaman | US Letter (8.5 x 11 inci) |
| Margin atas (top) | 0.75 inci (19.05 mm) |
| Margin bawah (bottom) | 1.0 inci (25.4 mm) |
| Margin kiri (left) | 0.625 inci (15.875 mm) |
| Margin kanan (right) | 0.625 inci (15.875 mm) |

## 2. Kolom & Lebar Teks
| Parameter | Nilai |
|-----------|-------|
| Jumlah kolom | 2 kolom |
| Lebar kolom | 3.5 inci (88.9 mm) |
| Jarak antarkolom (column gap) | 0.2 inci (5.08 mm) |
| Lebar teks total | 7.25 inci (184.15 mm) |

## 3. Font
| Elemen | Jenis & Ukuran |
|--------|----------------|
| Font utama | Times New Roman |
| Ukuran body | 10 pt |
| Judul paper (title) | 24 pt |
| Nama penulis | 11 pt |
| Afiliasi | 10 pt |
| Isi abstrak | 9 pt (bold) |
| Judul bagian (Heading 1) | 10 pt, huruf kapital kecil (small caps) |
| Caption tabel/gambar | 8 pt |

> **Catatan:** Dalam IEEEtran, font Times diaktifkan via opsi kelas. Bila ingin
> memaksa: `\usepackage{times}` atau `\usepackage{newtxtext,newtxmath}`.

## 4. Indentasi & Paragraf
| Parameter | Nilai |
|-----------|-------|
| Indentasi baris pertama | 1 em (~3.5 mm); otomatis oleh IEEEtran |
| Jarak antarbaris (line spacing) | Single (1.0) |
| Jarak antarparagraf | Tanpa jarak tambahan (indentasi sebagai pemisah) |
| Perataan teks | Justified (rata kiri-kanan) |

## 5. Struktur Dokumen IEEE
1. **Title** — 24 pt, di tengah, satu paragraf
2. **Author block** — nama + afiliasi, dapat memakai `\IEEEauthorblockN` /
   `\IEEEauthorblockA`
3. **Abstract** — 150--250 kata, satu paragraf, tercetak miring sebagian
4. **Index Terms / Keywords** — 3--5 kata kunci, diurutkan alfabetis
5. **Section** bernomor Romawi: I. Pendahuluan, II. Studi Literatur, dst.
6. **Subsection** — penomoran A, B, C, ...
7. **Referensi** — gaya IEEE, diberi nomor dalam tanda kurung siku [1]

## 6. Aturan Penulisan
- **Persamaan matematis**: diberi nomor dalam tanda kurung di kanan, dirujuk
  sebagai "Persamaan (1)"; variabel miring (italic), fungsi tegak (roman).
- **Tabel**: caption di **atas** tabel, contoh `\caption{...}\label{...}`.
- **Gambar**: caption di **bawah** gambar.
- **Rujukan**: `\cite{key}` untuk referensi, `\ref{label}` untuk tabel/gambar.
- **Singkatan**: didefinisikan saat pertama kali muncul.

## 7. Cara Kompilasi
```bash
pdflatex main.tex
pdflatex main.tex   # dijalankan 2x untuk referensi silang
```
Atau gunakan **Overleaf** (unggah folder `paper/` beserta `figures/`).

## 8. Referensi Template Resmi
- Link IEEE Template: https://www.ieee.org/conferences/publishing/templates
- Kelas LaTeX: `IEEEtran` (tersedia di semua distribusi TeX)
