@echo off
echo ============================================
echo  PHOTOSHOP CONTROLLER
echo ============================================
echo.
echo Iniciando aplicacion...
echo.

python photoshop_gui_full.py

if errorlevel 1 (
    echo.
    echo ERROR: No se pudo ejecutar el programa
    echo.
    echo Verifica que:
    echo 1. Python este instalado
    echo 2. Las dependencias esten instaladas
    echo 3. El archivo photoshop_gui_full.py exista
    echo.
    pause
)