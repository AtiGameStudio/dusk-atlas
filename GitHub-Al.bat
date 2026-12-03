@echo off
rem Ise baslarken: GitHub'daki son hali bu bilgisayara indirir. Asil isi araclar\github.ps1 yapar.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0araclar\github.ps1" al
pause
