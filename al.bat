@echo off
cd /d "%~dp0"
set REPO=https://github.com/AtiGameStudio/dusk-atlas.git
echo === GitHub'dan son hal aliniyor ===
if not exist ".git" (
  echo Ilk kurulum: proje bu klasore indiriliyor...
  git init -b main
  git remote add origin %REPO%
  git fetch origin
  git reset --hard origin/main
  git branch --set-upstream-to=origin/main main
) else (
  git add -A
  git commit -m "Yerel degisiklik %date% %time%" >nul 2>&1
  git pull --rebase --autostash origin main
)
if errorlevel 1 (
  echo.
  echo HATA: Alinamadi. Claude'a "al.bat hata verdi" yazin.
  pause
  exit /b 1
)
echo.
echo TAMAM: Son hal bu bilgisayarda. Claude Code'u bu klasorde acin.
pause
