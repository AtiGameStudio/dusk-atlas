# Videolari-Indir.bat'in asil isi.
# GitHub'daki hazir videolari (release dosyalari) Windows "Indirilenler" klasorune indirir.
# Yeni klasor ACMAZ; dosya adlari "DuskAtlas_" ile baslar.
# Zaten inmis ve boyutu ayni olan dosyalari atlar. Giris gerekmez (repo public).
param([string[]]$etiketler = @('hazir', 'demo', 'shorts'))
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$kok = Split-Path $PSScriptRoot -Parent
$hedef = (New-Object -ComObject Shell.Application).Namespace('shell:Downloads').Self.Path
if (-not $hedef) { $hedef = Join-Path $env:USERPROFILE 'Downloads' }
$api = 'https://api.github.com/repos/AtiGameStudio/dusk-atlas/releases/tags/'
$toplam = 0

foreach ($etiket in $etiketler) {
  try { $rel = Invoke-RestMethod -Uri ($api + $etiket) -Headers @{ 'User-Agent' = 'dusk-atlas' } }
  catch { continue }   # bu etiket henuz yok
  foreach ($a in $rel.assets) {
    if ($a.name -match '^t\d{3}\.png$') { continue }   # onizleme kareleri inmez
    $dosya = Join-Path $hedef ("DuskAtlas_" + $etiket + "_" + $a.name)
    if ((Test-Path $dosya) -and ((Get-Item $dosya).Length -eq $a.size)) { continue }
    $mb = [math]::Round($a.size / 1MB, 1)
    Write-Host "Indiriliyor: $etiket/$($a.name) ($mb MB)" -ForegroundColor Cyan
    Invoke-WebRequest -Uri $a.browser_download_url -OutFile $dosya -UseBasicParsing
    $toplam++
  }
}
if ($toplam -eq 0) { Write-Host 'Yeni video yok, hepsi zaten indirilmis.' -ForegroundColor Green }
else { Write-Host "TAMAM: $toplam dosya indirildi." -ForegroundColor Green }
Write-Host "Konum: $hedef"
