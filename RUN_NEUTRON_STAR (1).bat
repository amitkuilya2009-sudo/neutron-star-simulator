@echo off
cd /d "%~dp0"
py neutron_star.py
if errorlevel 1 python neutron_star.py
pause
