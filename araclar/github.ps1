# GitHub-Gonder.bat ve GitHub-Al.bat'in asil isi.
#   gonder : degisiklikleri kaydeder (commit) ve GitHub'a yollar (push)
#   al     : GitHub'daki son hali bu bilgisayara indirir (pull)
# Yeni PC: GitHub'dan ZIP indirip acilan klasorde GitHub-Al.bat calistirmak yeterli.
# Ilk seferde Git, tarayicida GitHub girisi isteyebilir (bir kez; sonra hatirlar).
# Video ciktilari (.mp4/.wav, output/) .gitignore'da: GitHub'a gitmez.
param([string]$islem = 'al')
$ErrorActionPreference = 'Continue'
$kok = Split-Path $PSScriptRoot -Parent
Set-Location $kok
$repo = 'https://github.com/AtiGameStudio/dusk-atlas.git'

$git = (Get-Command git -ErrorAction SilentlyContinue).Source
if (-not $git) { $git = 'C:\Program Files\Git\cmd\git.exe' }
if (-not (Test-Path $git)) {
  Write-Host 'Git bulunamadi. Kurmak icin: winget install Git.Git' -ForegroundColor Red
  exit 1
}

# ZIP'ten acilmis ya da hic baglanmamis klasor: GitHub'a bagla
if (-not (Test-Path (Join-Path $kok '.git'))) {
  Write-Host 'Ilk kurulum: klasor GitHub''a baglaniyor...' -ForegroundColor Yellow
  & $git init -b main | Out-Null
  & $git remote add origin $repo
  & $git fetch origin
  & $git reset --hard origin/main
  & $git branch --set-upstream-to=origin/main main | Out-Null
}

# bu repoda kayit adi yoksa ayarla (commit icin gerekli; public repo: gizli e-posta)
if (-not (& $git config user.name)) { & $git config user.name 'AtiGameStudio' }
if (-not (& $git config user.email)) { & $git config user.email 'AtiGameStudio@users.noreply.github.com' }

# guvenlik: video dosyalari takipte olmamali
$buyuk = & $git ls-files | Select-String -Pattern '\.(mp4|wav|mkv|mov)$'
if ($buyuk) {
  Write-Host 'DUR: video/ses dosyalari git takibinde gorunuyor, gonderilmedi!' -ForegroundColor Red
  $buyuk
  exit 1
}

if ($islem -eq 'gonder') {
  & $git add -A
  $degisen = & $git status --porcelain
  if ($degisen) {
    $tarih = Get-Date -Format 'yyyy-MM-dd HH:mm'
    & $git commit -m "Kayit: $tarih ($env:COMPUTERNAME)"
  }
  Write-Host 'GitHub''a gonderiliyor...' -ForegroundColor Cyan
  & $git push -u origin main
  if ($LASTEXITCODE -eq 0) { Write-Host 'TAMAM: GitHub guncel. Diger bilgisayarda GitHub-Al.bat calistir.' -ForegroundColor Green }
  else { Write-Host 'Gonderilemedi. Once GitHub-Al.bat calistirip tekrar dene (diger PC daha yeni olabilir).' -ForegroundColor Red }
} else {
  $degisen = & $git status --porcelain
  if ($degisen) {
    Write-Host 'Bu bilgisayarda gonderilmemis degisiklik var; once onlar kaydediliyor.' -ForegroundColor Yellow
    & $git add -A
    & $git commit -m "Kayit (almadan once): $(Get-Date -Format 'yyyy-MM-dd HH:mm') ($env:COMPUTERNAME)"
  }
  Write-Host 'GitHub''dan son hal aliniyor...' -ForegroundColor Cyan
  & $git pull --no-rebase origin main
  if ($LASTEXITCODE -eq 0) { Write-Host 'TAMAM: bu bilgisayar guncel.' -ForegroundColor Green }
  else { Write-Host 'Alinamadi (cakisma olabilir). Claude''a "GitHub-Al hata verdi" de.' -ForegroundColor Red }
}
