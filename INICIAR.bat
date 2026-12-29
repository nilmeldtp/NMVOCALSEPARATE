@echo off
cd /d "%~dp0"
if exist venv\ok.txt goto rodar
py -3.11 -m venv venv || py -3.12 -m venv venv || py -3.10 -m venv venv
if not exist venv\Scripts\python.exe goto erro
venv\Scripts\python -m pip install -r requirements.txt || goto erro
echo ok > venv\ok.txt
:rodar
venv\Scripts\python app.py
pause
exit /b
:erro
echo Falha na instalacao. Confira se o Python 3.11 esta instalado e se ha internet.
pause
