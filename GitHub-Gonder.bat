@echo off
rem Is bitince: degisiklikleri GitHub'a yollar. Asil isi araclar\github.ps1 yapar.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0araclar\github.ps1" gonder
pause
