# download_papers.ps1
# Download paper UTS (GTSRB, 2021+) yang open-access.
$paperDir = "C:\laragon\www\TUGAS Deep Learning\uts\paper"
New-Item -ItemType Directory -Path $paperDir -Force | Out-Null

# Daftar: nama file -> URL (open access: arXiv/MDPI/IEEE-oa)
$papers = @(
  @{ f="01_Khan_2022_adversarial_defense_GTSRB.pdf"; u="https://arxiv.org/pdf/2205.01225" },
  @{ f="02_Postovan_2023_binarized_NN_traffic_sign.pdf"; u="https://arxiv.org/pdf/2303.15005" },
  @{ f="03_Mingwin_2024_vision_transformers_tsr.pdf"; u="https://arxiv.org/pdf/2404.19066" },
  @{ f="04_Gimaletdinova_2025_occluded_road_sign.pdf"; u="https://arxiv.org/pdf/2503.18177" },
  @{ f="05_Ibrahim_2025_yolov8_traffic_sign.pdf"; u="https://arxiv.org/pdf/2504.02884" },
  @{ f="06_Xiao_2025_ultra_lightweight_bnn.pdf"; u="https://arxiv.org/pdf/2501.07808" },
  @{ f="07_Gan_2024_zero_shot_finegrained_tsr.pdf"; u="https://arxiv.org/pdf/2409.01534" },
  @{ f="08_Zhou_2021_region_attention_tsr.pdf"; u="https://www.mdpi.com/1424-8220/21/3/686/pdf" },
  @{ f="09_Zhang_2023_small_sample_tsr.pdf"; u="https://www.mdpi.com/1424-8220/23/11/5091/pdf" },
  @{ f="10_Alawaji_2024_multitask_tsr.pdf"; u="https://www.mdpi.com/1424-8220/24/11/3282/pdf" }
)

$ok = 0; $fail = 0
foreach ($p in $papers) {
  $dest = Join-Path $paperDir $p.f
  if (Test-Path $dest) { Write-Host "[skip] $($p.f) sudah ada"; $ok++; continue }
  Write-Host "[get ] $($p.f)"
  curl.exe -sL --max-time 90 -A "Mozilla/5.0" -o $dest $p.u 2>&1 | Out-Null
  if ((Test-Path $dest) -and ((Get-Item $dest).Length -gt 15000)) {
    Write-Host "       OK $([math]::Round((Get-Item $dest).Length/1KB,0)) KB"
    $ok++
  } else {
    Write-Host "       GAGAL/terlalu kecil -> hapus"
    Remove-Item $dest -Force -ErrorAction SilentlyContinue
    $fail++
  }
}
Write-Host "`nSelesai: $ok berhasil, $fail gagal."
Write-Host "Folder: $paperDir"
