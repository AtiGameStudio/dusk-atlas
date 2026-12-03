@echo off
cd /d "%~dp0"
echo === GitHub'a gonderiliyor ===
git add -A
git commit -m "Guncelleme %date% %time%" >nul 2>&1
git pull --rebase --autostash origin main
if errorlevel 1 (
  echo.
  echo HATA: Cekme sirasinda sorun cikti. Claude'a "gonder.bat hata verdi" yazin.
  pause
  exit /b 1
)
git push -u origin main
if errorlevel 1 (
  echo.
  echo HATA: Gonderilemedi. Claude'a "gonder.bat hata verdi" yazin.
  pause
  exit /b 1
)
echo.
echo TAMAM: Son hal GitHub'da.
pause
