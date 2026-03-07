@echo off
setlocal enabledelayedexpansion

echo.
echo ============================================================
echo S-LCA TIMELINE DASHBOARD - INICIO
echo ============================================================
echo.

REM Verificar Python
echo Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python no esta instalado
    echo.
    echo Descarga Python desde: https://www.python.org/downloads/
    echo IMPORTANTE: Marca la opcion "Add Python to PATH"
    echo.
    pause
    exit /b 1
)
echo OK - Python detectado

REM Verificar/instalar Streamlit
echo Verificando Streamlit...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Instalando dependencias (esto toma 1-2 minutos)...
    echo.
    python -m pip install --upgrade pip >nul 2>&1
    python -m pip install streamlit pandas numpy matplotlib seaborn plotly scikit-learn openpyxl
    if errorlevel 1 (
        echo.
        echo ERROR: Fallo la instalacion
        echo.
        pause
        exit /b 1
    )
    echo.
    echo OK - Streamlit instalado
) else (
    echo OK - Streamlit ya existe
)

REM Verificar archivo
echo Verificando archivo principal...
if not exist "slca_timeline_app.py" (
    echo.
    echo ERROR: No encuentro slca_timeline_app.py
    echo.
    echo Asegurate de que este script esta en la misma carpeta
    echo.
    pause
    exit /b 1
)
echo OK - Archivos encontrados

REM Ejecutar
echo.
echo ============================================================
echo INICIANDO APLICACION...
echo ============================================================
echo.
echo La aplicacion se abrira en tu navegador
echo Si no se abre automaticamente, ve a: http://localhost:8501
echo.

python -m streamlit run slca_timeline_app.py --logger.level=warning

pause
