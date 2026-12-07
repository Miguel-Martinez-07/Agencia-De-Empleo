@echo off
cd /d "%~dp0"
title Empleos - Python + SQLite
echo ================================================
echo       EMPLEOS - Plataforma de oportunidades
echo ================================================
where py >nul 2>nul
if %errorlevel%==0 (set PYTHON=py) else (set PYTHON=python)
if not exist .venv (
  echo [1/3] Creando entorno virtual...
  %PYTHON% -m venv .venv
  if errorlevel 1 goto error
)
echo [2/3] Preparando dependencias...
.venv\Scripts\python.exe -m pip install --disable-pip-version-check -r requirements.txt
if errorlevel 1 goto error
echo [3/3] Iniciando Empleos...
echo Abre http://127.0.0.1:5000 en tu navegador.
echo Para detener el servidor, presiona CTRL+C.
.venv\Scripts\python.exe app.py
pause
exit /b 0
:error
echo.
echo No se pudo iniciar. Verifica que Python 3.10 o superior este instalado.
pause
exit /b 1
