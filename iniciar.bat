@echo off
REM Votador La Granja VIP - Ejecutable directo
REM Solo necesita Python instalado (pero es portable)

setlocal enabledelayedexpansion

echo =====================================
echo   VOTADOR LA GRANJA VIP
echo =====================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no está instalado
    echo.
    echo Descarga Python desde: https://www.python.org/
    echo Asegúrate de marcar "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

REM Ejecutar la interfaz
python "%~dp0interfaz_votador.py"

if errorlevel 1 (
    echo.
    echo [ERROR] Algo salió mal
    pause
)
