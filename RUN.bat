@echo off
REM Script para ejecutar S-LCA Timeline Dashboard en Windows
REM Uso: doble clic en este archivo

echo.
echo ============================================
echo   🌱 S-LCA Timeline Dashboard
echo ============================================
echo.

REM Verificar si streamlit está instalado
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo ❌ Streamlit no está instalado
    echo.
    echo Instálalo con:
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

echo ✓ Streamlit detectado
echo.
echo 🚀 Iniciando aplicación...
echo    (Se abrirá en tu navegador en unos segundos)
echo.

REM Ejecutar streamlit
streamlit run slca_timeline_app.py --logger.level=warning

pause
