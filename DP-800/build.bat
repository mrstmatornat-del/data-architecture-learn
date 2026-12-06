@echo off
chcp 65001 >nul
cd /d "%~dp0"
python build.py
if errorlevel 1 (
  echo.
  echo Build loi. Kiem tra da cai Python 3 chua ^(lenh: python --version^).
  pause
)
