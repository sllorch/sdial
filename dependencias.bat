@echo off
echo ============================================
echo  PASO 2: INSTALAR DEPENDENCIAS
echo ============================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en PATH
    echo.
    echo Ejecuta: 1_instalar_python.bat
    echo.
    pause
    exit /b 1
)

echo Python encontrado: 
python --version
echo.

echo Actualizando pip...
python -m pip install --upgrade pip

echo.
echo Instalando librerias necesarias...
pip install pyserial
pip install pyautogui
pip install pillow

echo.
echo ============================================
echo  INSTALACION COMPLETADA
echo ============================================
echo.
echo Ahora puedes ejecutar: 3_ejecutar_programa.bat
echo.
pause