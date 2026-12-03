@echo off
cd /d "%~dp0"
py run_all.py
if errorlevel 1 python run_all.py
if errorlevel 1 pause
