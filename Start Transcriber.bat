@echo off
title Video Transcriber
echo Starting Video Transcriber...
start "" http://localhost:5000
python "%~dp0app.py"
pause
