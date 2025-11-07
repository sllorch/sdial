@echo off
chcp 65001 > nul
cls
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ENCODER CONTROLLER - VERSIÓN PORTABLE                  ║
echo ╚══════════════════════════════════════════════════════════╝
echo.

echo [1/4] Instalando dependencias...
pip install pyinstaller Pillow

echo.
echo [2/4] Creando icono...
python create_icon.py

echo.
echo [3/4] Creando ejecutable portable...
pyinstaller --clean --noconfirm ^
    --name="EncoderController-Portable" ^
    --onefile ^
    --windowed ^
    --icon=icon.ico ^
    --add-data="scripts;scripts" ^
    --hidden-import=win32com.client ^
    --hidden-import=pyautogui ^
    --hidden-import=serial ^
    app.py

echo.
echo [4/4] Creando paquete portable...
if not exist "portable" mkdir portable
copy "dist\EncoderController-Portable.exe" "portable\"
xcopy "scripts" "portable\scripts\" /E /I /Y
copy "arduino controller.ino" "portable\"
copy "NUEVA_LOGICA.md" "portable\"
copy "CONEXIONES_LED.md" "portable\"

echo.
echo Creando README para portable...
(
echo ENCODER CONTROLLER - VERSIÓN PORTABLE
echo =====================================
echo.
echo INSTRUCCIONES DE USO:
echo.
echo 1. Conecta tu Arduino Nano al puerto USB
echo 2. Abre Arduino IDE y carga el firmware "arduino controller.ino"
echo 3. Ejecuta "EncoderController-Portable.exe"
echo 4. Selecciona el puerto COM y conecta
echo.
echo REQUISITOS:
echo - Windows 7 o superior
echo - Puerto USB disponible
echo - Arduino Nano con el firmware cargado
echo.
echo NO REQUIERE INSTALACIÓN - Puedes copiar esta carpeta a cualquier PC
echo.
echo Para más información, consulta los archivos .md incluidos
) > "portable\LEEME.txt"

echo.
echo [LIMPIEZA]
if exist build rmdir /s /q build
if exist EncoderController-Portable.spec del EncoderController-Portable.spec

echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ✓ VERSIÓN PORTABLE CREADA                              ║
echo ╚══════════════════════════════════════════════════════════╝
echo.
echo La carpeta "portable" contiene todo lo necesario
echo Puedes copiarla a una USB o enviarla por correo
echo.
pause
