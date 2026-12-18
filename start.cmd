@echo off
cd /d "%~dp0"
py -c "import flask,pandas,numpy,sklearn" || py -m pip install -r requirements.txt
py app.py
pause
