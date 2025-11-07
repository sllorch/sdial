@echo off
chcp 65001 > nul
cls
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ENCODER CONTROLLER - PAQUETE ZIP COMPLETO              ║
echo ╚══════════════════════════════════════════════════════════╝
echo.

echo [1/5] Verificando Python y dependencias...
python --version
if errorlevel 1 (
    echo ✗ Python no encontrado
    pause
    exit /b 1
)

echo.
echo [2/5] Creando estructura de carpetas...
if not exist "release" mkdir release
if not exist "release\EncoderController" mkdir release\EncoderController
if not exist "release\EncoderController\scripts" mkdir release\EncoderController\scripts
if not exist "release\EncoderController\docs" mkdir release\EncoderController\docs
if not exist "release\EncoderController\firmware" mkdir release\EncoderController\firmware

echo.
echo [3/5] Copiando archivos...
copy "app.py" "release\EncoderController\"
copy "dependencias.bat" "release\EncoderController\"
copy "programa.bat" "release\EncoderController\"
copy "arduino controller.ino" "release\EncoderController\firmware\"
xcopy "scripts\*.jsx" "release\EncoderController\scripts\" /Y
copy "scripts\README.md" "release\EncoderController\scripts\"
copy "NUEVA_LOGICA.md" "release\EncoderController\docs\"
copy "CONEXIONES_LED.md" "release\EncoderController\docs\"
copy "ESTADO_PROYECTO.md" "release\EncoderController\docs\"

echo.
echo [4/5] Creando archivo de instrucciones...
(
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ENCODER CONTROLLER v2.1 - INSTRUCCIONES DE INSTALACIÓN ║
echo ╚══════════════════════════════════════════════════════════╝
echo.
echo REQUISITOS DEL SISTEMA:
echo ========================
echo • Windows 7 o superior
echo • Python 3.7 o superior
echo • Arduino IDE ^(para cargar el firmware^)
echo • Puerto USB disponible
echo.
echo INSTALACIÓN PASO A PASO:
echo ========================
echo.
echo 1. INSTALAR PYTHON ^(si no lo tienes^):
echo    • Descarga desde: https://www.python.org/downloads/
echo    • Durante la instalación marca "Add Python to PATH"
echo.
echo 2. INSTALAR DEPENDENCIAS:
echo    • Ejecuta: dependencias.bat
echo    • Espera a que se instalen todas las librerías
echo.
echo 3. CARGAR FIRMWARE AL ARDUINO:
echo    • Abre Arduino IDE
echo    • Abre: firmware\arduino controller.ino
echo    • Selecciona placa: Arduino Nano
echo    • Selecciona puerto COM correcto
echo    • Click en "Upload"
echo.
echo 4. CONFIGURAR PHOTOSHOP ^(opcional, para color picker^):
echo    • Abre Photoshop
echo    • Edit → Preferences → General
echo    • Habilita "Enable Remote Connections"
echo.
echo 5. EJECUTAR LA APLICACIÓN:
echo    • Conecta el Arduino al USB
echo    • Ejecuta: programa.bat
echo    • O ejecuta: python app.py
echo.
echo CONTROL BÁSICO:
echo ===============
echo • BTN1-4: Seleccionar SET ^(A, B, C, D^)
echo • BTN0 corto: Cambiar propiedad / Zoom 100%%
echo • BTN0 sostenido: Ajustar a pantalla ^(en SET C^)
echo • Encoder: Ajustar valor de propiedad activa
echo.
echo SETS DISPONIBLES:
echo =================
echo • SET A ^(BTN1^): Color Picker ^(HUE, Saturación, Luminosidad^)
echo • SET B ^(BTN2^): Propiedades Pincel ^(Tamaño, Opacidad, Flujo^)
echo • SET C ^(BTN3^): Zoom Control
echo • SET D ^(BTN4^): Disponible para futuras funciones
echo.
echo DOCUMENTACIÓN:
echo ==============
echo • docs\NUEVA_LOGICA.md - Explicación detallada del sistema
echo • docs\CONEXIONES_LED.md - Diagrama de conexiones hardware
echo • docs\ESTADO_PROYECTO.md - Estado actual y características
echo • scripts\README.md - Información sobre scripts de Photoshop
echo.
echo SOLUCIÓN DE PROBLEMAS:
echo ======================
echo • Si no se conecta el Arduino:
echo   - Verifica que el puerto COM sea correcto
echo   - Reinstala drivers CH340 ^(si usa chip CH340^)
echo   - Prueba otro cable USB
echo.
echo • Si los scripts de Photoshop no funcionan:
echo   - Verifica que Photoshop esté abierto
echo   - Habilita "Enable Remote Connections"
echo   - Reinstala pywin32: pip install --force-reinstall pywin32
echo.
echo • Si hay errores de Python:
echo   - Ejecuta: dependencias.bat
echo   - Verifica que Python esté en PATH
echo.
echo SOPORTE:
echo ========
echo Para más ayuda, consulta la documentación en la carpeta docs\
echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ¡Disfruta tu Encoder Controller!                       ║
echo ╚══════════════════════════════════════════════════════════╝
) > "release\EncoderController\INSTRUCCIONES.txt"

echo.
echo [5/5] Creando archivo ZIP...
powershell -command "Compress-Archive -Path 'release\EncoderController\*' -DestinationPath 'release\EncoderController-v2.1.zip' -Force"

echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║  ✓ PAQUETE CREADO EXITOSAMENTE                          ║
echo ╚══════════════════════════════════════════════════════════╝
echo.
echo Archivo creado: release\EncoderController-v2.1.zip
echo.
echo Este archivo contiene:
echo   • Código fuente completo
echo   • Scripts de instalación
echo   • Firmware Arduino
echo   • Documentación completa
echo   • Instrucciones detalladas
echo.
echo Puedes enviarlo a cualquier PC con Windows y seguir las instrucciones
echo.
pause
