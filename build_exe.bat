@echo off
echo ========================================
echo  ENCODER CONTROLLER - BUILD EXECUTABLE
echo ========================================
echo.

echo [1/3] Instalando PyInstaller...
pip install pyinstaller

echo.
echo [2/3] Creando ejecutable...
pyinstaller --name="EncoderController" ^
    --onefile ^
    --windowed ^
    --icon=icon.ico ^
    --add-data "scripts;scripts" ^
    app.py

echo.
echo [3/3] Limpiando archivos temporales...
rmdir /s /q build
del EncoderController.spec

echo.
echo ========================================
echo  COMPLETADO!
echo  Ejecutable en: dist\EncoderController.exe
echo ========================================
pause
