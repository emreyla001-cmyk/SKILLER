# REA kanit uretici (MCP kaydi gerekmez; npx fallback).
# Kullanim:  powershell -File rea-calistir.ps1 -Yol "C:\...\repo" -Cikti "C:\...\kanit.json"
param(
  [Parameter(Mandatory = $true)][string]$Yol,
  [string]$Cikti = "$env:TEMP\rea-kanit.json"
)
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $Yol)) { throw "Yol bulunamadi: $Yol" }
$npx = (Get-Command npx.cmd -ErrorAction SilentlyContinue).Source
if (-not $npx) { $npx = (Get-Command npx -ErrorAction SilentlyContinue).Source }
if (-not $npx) { throw "npx bulunamadi - Node.js 22+ gerekli" }
Write-Host "REA kaniti uretiliyor: $Yol"
$Start = Get-Date
Start-Process -FilePath $npx -ArgumentList @("-y", "rea-agents@6.5.0", "analyze-javascript-application", $Yol, "--json") `
  -NoNewWindow -Wait -RedirectStandardOutput $Cikti -RedirectStandardError "$Cikti.err.txt"
$sn = [math]::Round(((Get-Date) - $Start).TotalSeconds, 1)
if (-not (Test-Path $Cikti)) { throw "Kanit dosyasi olusmadi - stderr: $Cikti.err.txt" }
Write-Host ("Kanit: {0} ({1} bayt, {2} sn)" -f $Cikti, (Get-Item $Cikti).Length, $sn)
Write-Host "Ozet almak icin: node <skill>\scripts\rea-ozet.js `"$Cikti`""
