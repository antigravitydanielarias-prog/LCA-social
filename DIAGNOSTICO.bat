@echo off
REM Script de diagnóstico para S-LCA Timeline Dashboard
REM Verifica que todas las dependencias estén instaladas

echo.
echo ============================================
echo   🔍 DIAGNÓSTICO S-LCA TIMELINE
echo ============================================
echo.

setlocal enabledelayedexpansion

REM Contador de checks
set "checks_passed=0"
set "checks_failed=0"

REM Función para hacer checks
echo [1/7] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python NO detectado
    set /a checks_failed+=1
) else (
    echo ✓ Python OK
    set /a checks_passed+=1
)

echo [2/7] Verificando Streamlit...
python -c "import streamlit; print(streamlit.__version__)" >nul 2>&1
if errorlevel 1 (
    echo ❌ Streamlit NO instalado
    set /a checks_failed+=1
) else (
    python -c "import streamlit; print('✓ Streamlit', streamlit.__version__)"
    set /a checks_passed+=1
)

echo [3/7] Verificando Pandas...
python -c "import pandas; print('✓ Pandas', pandas.__version__)" >nul 2>&1
if errorlevel 1 (
    echo ❌ Pandas NO instalado
    set /a checks_failed+=1
) else (
    python -c "import pandas; print('✓ Pandas', pandas.__version__)"
    set /a checks_passed+=1
)

echo [4/7] Verificando NumPy...
python -c "import numpy; print('✓ NumPy', numpy.__version__)" >nul 2>&1
if errorlevel 1 (
    echo ❌ NumPy NO instalado
    set /a checks_failed+=1
) else (
    python -c "import numpy; print('✓ NumPy', numpy.__version__)"
    set /a checks_passed+=1
)

echo [5/7] Verificando Plotly...
python -c "import plotly; print('✓ Plotly OK')" >nul 2>&1
if errorlevel 1 (
    echo ❌ Plotly NO instalado
    set /a checks_failed+=1
) else (
    python -c "import plotly; print('✓ Plotly OK')"
    set /a checks_passed+=1
)

echo [6/7] Verificando Matplotlib...
python -c "import matplotlib; print('✓ Matplotlib OK')" >nul 2>&1
if errorlevel 1 (
    echo ❌ Matplotlib NO instalado
    set /a checks_failed+=1
) else (
    python -c "import matplotlib; print('✓ Matplotlib OK')"
    set /a checks_passed+=1
)

echo [7/7] Verificando scikit-learn...
python -c "import sklearn; print('✓ scikit-learn OK')" >nul 2>&1
if errorlevel 1 (
    echo ❌ scikit-learn NO instalado
    set /a checks_failed+=1
) else (
    python -c "import sklearn; print('✓ scikit-learn OK')"
    set /a checks_passed+=1
)

echo.
echo ============================================
echo   RESULTADO: %checks_passed%/7 checks pasados
echo ============================================
echo.

if %checks_failed% gtr 0 (
    echo ❌ Hay dependencias faltantes
    echo.
    echo Soluciona el problema con:
    echo   pip install -r requirements.txt
    echo.
) else (
    echo ✓ ¡TODO OK! Puedes ejecutar RUN.bat
    echo.
)

pause
