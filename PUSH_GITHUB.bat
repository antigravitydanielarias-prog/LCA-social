@echo off
setlocal enabledelayedexpansion

echo.
echo ============================================================
echo SUBIR CAMBIOS A GITHUB
echo ============================================================
echo.

REM Verificar que estamos en un repositorio git
if not exist ".git" (
    echo ERROR: No estamos en un repositorio Git
    echo.
    echo Primero clona el repositorio:
    echo   git clone https://github.com/antigravitydanielarias-prog/LCA-social.git
    echo   cd LCA-social
    echo.
    pause
    exit /b 1
)

echo Verificando estado de Git...
git status >nul 2>&1
if errorlevel 1 (
    echo ERROR: No se puede acceder a Git
    echo.
    pause
    exit /b 1
)

echo.
echo Archivos a subir:
git status --short
echo.

set /p mensaje="Mensaje del commit (ej: 'Add Streamlit Cloud files'): "

if "%mensaje%"=="" (
    set "mensaje=Update"
)

echo.
echo Agregando archivos...
git add streamlit_app.py .streamlit/config.toml .gitignore requirements.txt

echo Haciendo commit...
git commit -m "%mensaje%"

echo Subiendo a GitHub...
git push origin main

if errorlevel 1 (
    echo.
    echo ERROR: No se pudo hacer push
    echo.
    echo Verifica que:
    echo 1. Git esta configurado: git config --list
    echo 2. Tienes permisos en el repositorio
    echo 3. Estoy conectado a internet
    echo.
) else (
    echo.
    echo ============================================================
    echo EXITO! Los cambios estan en GitHub
    echo ============================================================
    echo.
    echo Ahora ve a https://share.streamlit.io/
    echo y crea un nuevo deployment con:
    echo   Repository: antigravitydanielarias-prog/LCA-social
    echo   Branch: main
    echo   Main file: streamlit_app.py
    echo.
)

pause
