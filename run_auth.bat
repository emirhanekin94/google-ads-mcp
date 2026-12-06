@echo off
cd /d %~dp0
echo ======================================================
echo    Google Ads Yetkilendirme Scripti Calistiriliyor...
echo ======================================================
venv\Scripts\python.exe authenticate.py
pause

