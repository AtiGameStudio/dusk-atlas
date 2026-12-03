@echo off
rem GitHub'da hazir olan videolari Indirilenler klasorune indirir (DuskAtlas_ ile baslayan dosyalar).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0araclar\indir.ps1"
pause
