param([string]$Kaynak = "C:\Users\EMRE\.agents\skills", [string]$Hedef = "..\AYRILMIS\SINIF")
$index = Get-Content (Join-Path $PSScriptRoot "index.json") -Raw | ConvertFrom-Json
$kopyalanan = 0; $atlanan = 0
foreach ($r in $index) {
  $src = Join-Path $Kaynak $r.n
  if (-not (Test-Path $src)) { $atlanan++; continue }
  $dest = Join-Path $Hedef $r.n
  New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
  Copy-Item -Path $src -Destination $dest -Recurse -Force
  $kopyalanan++
}
Write-Host "Kopyalanan: $kopyalanan · Atlanan: $atlanan (kaynak silinmedi)"
