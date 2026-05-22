@echo off
cd /d "%~dp0"
call venv\Scripts\activate
python yt_converter.py
pause