@echo off
chcp 65001 > nul
echo.
echo ═══════════════════════════════════════════════════════════════
echo   🔄 ACTUALIZAR PORTABLE CON CONFIGURACIÓN
echo ═══════════════════════════════════════════════════════════════
echo.

REM Verificar que existe el portable
if not exist "portable\" (
    echo ❌ ERROR: No existe la carpeta portable\
    echo    Ejecuta crear_portable.bat primero
    pause
    exit /b 1
)

REM Verificar que existe config.json
if not exist "config.json" (
    echo ⚠️  ADVERTENCIA: No existe config.json
    echo    Se usará la configuración predeterminada
    echo.
)

echo 📦 Copiando archivos de configuración...
echo.

REM Copiar config.json al portable
if exist "config.json" (
    copy /Y "config.json" "portable\config.json" > nul
    echo ✅ config.json → portable\
)

REM Copiar config_editor.py al portable
if exist "config_editor.py" (
    copy /Y "config_editor.py" "portable\config_editor.py" > nul
    echo ✅ config_editor.py → portable\
)

REM Copiar documentación de configuración
if exist "CONFIGURACION.md" (
    copy /Y "CONFIGURACION.md" "portable\CONFIGURACION.md" > nul
    echo ✅ CONFIGURACION.md → portable\
)

echo.
echo ═══════════════════════════════════════════════════════════════
echo   ✅ ACTUALIZACIÓN COMPLETADA
echo ═══════════════════════════════════════════════════════════════
echo.
echo 📂 Archivos actualizados en: portable\
echo.
echo 🎯 Ahora puedes:
echo    1. Probar el ejecutable: portable\EncoderController-Portable.exe
echo    2. Editar config.json en portable\ para personalizar
echo    3. Comprimir portable\ para distribuir
echo.

pause
