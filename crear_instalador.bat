@echo off
chcp 65001 > nul
cls
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ENCODER CONTROLLER - CONSTRUCTOR DE INSTALADOR         ║
echo ║  Versión 2.1                                             ║
echo ╚══════════════════════════════════════════════════════════╝
echo.

echo [PASO 1/5] Verificando dependencias...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo   → Instalando PyInstaller...
    pip install pyinstaller
) else (
    echo   ✓ PyInstaller instalado
)

pip show Pillow >nul 2>&1
if errorlevel 1 (
    echo   → Instalando Pillow...
    pip install Pillow
) else (
    echo   ✓ Pillow instalado
)

echo.
echo [PASO 2/5] Creando icono...
python create_icon.py
if errorlevel 1 (
    echo   ✗ Error creando icono
    pause
    exit /b 1
)
echo   ✓ Icono creado

echo.
echo [PASO 3/5] Compilando aplicación con PyInstaller...
echo   Esto puede tardar varios minutos...
pyinstaller --clean --noconfirm ^
    --name="EncoderController" ^
    --onefile ^
    --windowed ^
    --icon=icon.ico ^
    --add-data="scripts;scripts" ^
    --hidden-import=win32com.client ^
    --hidden-import=pyautogui ^
    --hidden-import=serial ^
    app.py

if errorlevel 1 (
    echo   ✗ Error en PyInstaller
    pause
    exit /b 1
)
echo   ✓ Ejecutable creado en dist\EncoderController.exe

echo.
echo [PASO 4/5] Verificando Inno Setup...
if exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
    echo   ✓ Inno Setup encontrado
    echo.
    echo [PASO 5/5] Creando instalador...
    "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
    
    if errorlevel 1 (
        echo   ✗ Error creando instalador
    ) else (
        echo   ✓ Instalador creado en: installer\EncoderController-Setup-2.1.exe
    )
) else (
    echo   ⚠ Inno Setup no encontrado
    echo.
    echo   Para crear el instalador:
    echo   1. Descarga Inno Setup: https://jrsoftware.org/isdl.php
    echo   2. Instálalo
    echo   3. Ejecuta este script nuevamente
    echo.
    echo   O usa el ejecutable directamente de: dist\EncoderController.exe
)

echo.
echo [LIMPIEZA] Eliminando archivos temporales...
if exist build rmdir /s /q build
if exist EncoderController.spec del EncoderController.spec

echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ✓ PROCESO COMPLETADO                                    ║
echo ╚══════════════════════════════════════════════════════════╝
echo.
echo Archivos generados:
echo   • Ejecutable: dist\EncoderController.exe
if exist "installer\EncoderController-Setup-2.1.exe" (
    echo   • Instalador: installer\EncoderController-Setup-2.1.exe
)
echo.
pause
