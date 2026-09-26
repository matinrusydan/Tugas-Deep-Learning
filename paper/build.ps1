# =============================================================================
#  Build script: menghasilkan PDF dan DOCX (format IEEE) dari main.tex
#
#  Menghasilkan:
#    - main.pdf             : dari LaTeX (pdflatex)  -> format IEEE asli (paling rapi)
#    - main.docx            : dari LaTeX via pandoc + build_docx.py (styles IEEE)
#    - main_from_docx.pdf   : dari main.docx (Microsoft Word) -> PDF alternatif
#
#  Prasyarat: MiKTeX (pdflatex), Pandoc, Microsoft Word,
#             Python + python-docx + pywin32
#  Jalankan dari folder paper/ :  powershell -ExecutionPolicy Bypass -File build.ps1
# =============================================================================

$ErrorActionPreference = "Stop"
$PAPER = Split-Path -Parent $MyInvocation.MyCommand.Path
$MIKTEX = "$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64"
$PANDOC = "$env:LOCALAPPDATA\Pandoc\pandoc.exe"
$PY = "C:\laragon\www\NLP Version 2\.venv\Scripts\python.exe"

Write-Host "== [1/3] Compile LaTeX -> PDF ==" -ForegroundColor Cyan
& "$MIKTEX\pdflatex.exe" -interaction=nonstopmode -output-directory="$PAPER" "$PAPER\main.tex"
& "$MIKTEX\pdflatex.exe" -interaction=nonstopmode -output-directory="$PAPER" "$PAPER\main.tex"

Write-Host "== [2/3] LaTeX -> DOCX (pandoc + styles IEEE) ==" -ForegroundColor Cyan
# 1) DOCX bersih dari pandoc (konten + gambar)
& $PANDOC "$PAPER\main.tex" -f latex -t docx -o "$PAPER\main_pandoc_clean.docx" --resource-path="$PAPER\figures"
# 2) Terapkan styles + numbering IEEE (format IEEE dua kolom, heading I/II/III, caption italic)
& $PY "$PAPER\build_docx.py"

Write-Host "== [3/3] DOCX -> PDF (Microsoft Word) ==" -ForegroundColor Cyan
& $PY -c "import win32com.client; w=win32com.client.Dispatch('Word.Application'); w.Visible=False; d=w.Documents.Open(r'$PAPER\main.docx'); d.SaveAs(r'$PAPER\main_from_docx.pdf', FileFormat=17); d.Close(False); w.Quit()"

# Bersihkan file bantu LaTeX
Remove-Item "$PAPER\main.aux","$PAPER\main.log","$PAPER\main.out" -ErrorAction SilentlyContinue

Write-Host "Selesai. Output: main.pdf, main.docx, main_from_docx.pdf" -ForegroundColor Green
