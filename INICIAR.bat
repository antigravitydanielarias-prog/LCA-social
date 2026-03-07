@echo off
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

REM ============================================================
REM S-LCA TIMELINE - Script de inicio automático
REM Intenta instalar y ejecutar todo automáticamente
REM ============================================================

echo.
echo ============================================================
echo    🌱 S-LCA TIMELINE DASHBOARD - INICIO AUTOMÁTICO
echo ============================================================
echo.

REM Verificar Python
echo [PASO 1/4] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ❌ ERROR: Python no está instalado o no está en PATH
    echo.
    echo Solución:
    echo 1. Descarga Python desde: https://www.python.org/downloads/
    echo 2. Durante la instalación, MARCA la opción:
    echo    ☑ Add Python to PATH
    echo 3. Reinicia Windows
    echo 4. Ejecuta este script de nuevo
    echo.
    pause
    exit /b 1
)
echo ✓ Python detectado

REM Verificar Streamlit
echo [PASO 2/4] Verificando Streamlit...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Streamlit no está instalado. Instalando...
    echo.
    python -m pip install --upgrade pip >nul 2>&1
    python -m pip install streamlit pandas numpy matplotlib seaborn plotly scikit-learn openpyxl
    if errorlevel 1 (
        echo.
        echo ❌ Error en la instalación
        echo.
        pause
        exit /b 1
    )
    echo.
    echo ✓ Streamlit instalado correctamente
) else (
    echo ✓ Streamlit ya está instalado
)

REM Verificar archivo principal
echo [PASO 3/4] Verificando archivo principal...
if not exist "slca_timeline_app.py" (
    echo.
    echo ❌ ERROR: No encuentro slca_timeline_app.py
    echo.
    echo Asegúrate de que este script está en la misma carpeta que:
    echo   - slca_timeline_app.py
    echo   - requirements.txt
    echo.
    pause
    exit /b 1
)
echo ✓ Archivos encontrados

REM Ejecutar aplicación
echo [PASO 4/4] Iniciando aplicación...
echo.
echo 🚀 La aplicación se abrirá automáticamente en tu navegador
echo    Si no se abre, ve a: http://localhost:8501
echo.

python -m streamlit run slca_timeline_app.py --logger.level=warning

pause