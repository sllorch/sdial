# 📥 INSTALACIÓN - Pi Pico Encoder Controller

## 🎯 Objetivo

Instalar CircuitPython y el firmware del Encoder Controller en tu Raspberry Pi Pico.

---

## 📋 Requisitos

### Hardware
- 1x Raspberry Pi Pico (RP2040)
- 1x Cable USB Micro-B
- 1x Encoder Rotatorio
- 5x Botones
- 5x LEDs (opcional)
- Protoboard y cables

### Software
- Ninguno especial (CircuitPython se instala directamente)
- Editor de texto (VSCode, Thonny, Mu Editor)

---

## 🚀 Instalación Paso a Paso

### PASO 1: Instalar CircuitPython (5 minutos)

#### 1.1 Descargar Firmware
1. Ve a: https://circuitpython.org/board/raspberry_pi_pico/
2. Descarga la **última versión estable** (ej: `adafruit-circuitpython-raspberry_pi_pico-en_US-8.x.x.uf2`)

#### 1.2 Entrar en Modo BOOTSEL
1. **Desconecta** el Pi Pico del USB
2. **Mantén presionado** el botón **BOOTSEL** (botón blanco en el Pico)
3. **Mientras mantienes BOOTSEL**, conecta el USB al PC
4. **Suelta BOOTSEL**
5. El Pico aparecerá como una unidad llamada **RPI-RP2**

#### 1.3 Copiar Firmware
1. Abre la unidad **RPI-RP2**
2. Arrastra y suelta el archivo `.uf2` descargado
3. El Pico se desconectará y reiniciará automáticamente
4. Aparecerá una nueva unidad llamada **CIRCUITPY**

**✅ CircuitPython instalado correctamente!**

---

### PASO 2: Instalar Librerías (2 minutos)

#### 2.1 Descargar Bundle de Librerías
1. Ve a: https://circuitpython.org/libraries
2. Descarga **Bundle for Version 8.x** (match con tu versión de CircuitPython)
3. Descomprime el archivo `.zip`

#### 2.2 Copiar Librerías Necesarias
Del bundle descomprimido, copia estas carpetas/archivos a `CIRCUITPY/lib/`:

```
CIRCUITPY/
└── lib/
    ├── adafruit_hid/              # Carpeta completa
    │   ├── __init__.py
    │   ├── keyboard.py
    │   ├── keycode.py
    │   ├── consumer_control.py
    │   └── consumer_control_code.py
    └── (otras librerías si las necesitas)
```

**Ruta completa del bundle:**
```
adafruit-circuitpython-bundle-8.x-mpy-YYYYMMDD/lib/adafruit_hid/
```

**Copiar a:**
```
CIRCUITPY/lib/adafruit_hid/
```

---

### PASO 3: Instalar Firmware del Encoder Controller (1 minuto)

#### 3.1 Copiar Archivos
Desde este repositorio, copia los siguientes archivos a **CIRCUITPY**:

```
firmware/circuitpython/code.py  →  CIRCUITPY/code.py
firmware/circuitpython/boot.py  →  CIRCUITPY/boot.py
```

#### 3.2 Estructura Final
```
CIRCUITPY/
├── boot.py                    # Configuración de inicio
├── code.py                    # Firmware principal
├── lib/
│   └── adafruit_hid/          # Librería HID
└── (otros archivos de sistema)
```

**✅ Firmware instalado!**

---

### PASO 4: Conectar Hardware (10 minutos)

Ver esquema de conexiones en `docs/PINOUT.md`

#### Conexiones Básicas
```
Encoder:
  DT  → GP2
  CLK → GP3
  SW  → GP4 (BTN0)
  VCC → 3.3V (IMPORTANTE: NO 5V)
  GND → GND

Botones:
  BTN1 → GP5 (y GND)
  BTN2 → GP6 (y GND)
  BTN3 → GP7 (y GND)
  BTN4 → GP8 (y GND)

LEDs (opcional):
  General → GP9 → 220Ω → LED → GND
  LED1 → GP10 → 220Ω → LED → GND
  LED2 → GP11 → 220Ω → LED → GND
  LED3 → GP12 → 220Ω → LED → GND
  LED4 → GP13 → 220Ω → LED → GND
```

**⚠️ IMPORTANTE:**
- El encoder debe ir a **3.3V**, NO a 5V
- Los botones usan **pull-up interno** (no necesitan resistencias)
- Los LEDs **requieren resistencias** de 220Ω

---

### PASO 5: Probar (2 minutos)

#### 5.1 Verificar Consola Serial
1. Abre **Thonny IDE** o **PuTTY**
2. Conecta al puerto serial del Pico
3. Deberías ver:
   ```
   ==================================================
     Encoder Controller - Pi Pico (RP2040)
     CircuitPython Edition v1.0
   ==================================================
   [INIT] USB HID habilitado
   [INIT] Encoder configurado (GP2, GP3)
   [INIT] Botones: BTN0-4 (GP4-8)
   [INIT] SET activo: COLOR PICKER
   ==================================================
   
   [READY] Esperando input...
   ```

#### 5.2 Probar Funcionalidad
1. Abre **Notepad** o **Photoshop**
2. **Gira el encoder**: Deberían aparecer `[` o `]`
3. **Presiona BTN1-4**: Cambia de SET (mira la consola serial)
4. **Presiona BTN0**: Debería enviar teclas según el SET activo

**✅ ¡Todo funciona!**

---

## 🐛 Solución de Problemas

### El Pico no aparece como RPI-RP2
**Solución:**
- Verifica que mantienes **BOOTSEL presionado** antes de conectar USB
- Prueba con otro cable USB (debe ser cable de datos, no solo carga)
- Prueba con otro puerto USB

### Aparece RPI-RP2 pero no CIRCUITPY después de copiar .uf2
**Solución:**
- Verifica que descargaste el archivo correcto para **raspberry_pi_pico**
- No uses versiones para Pico W o Pico 2
- Intenta con una versión anterior de CircuitPython

### Error "No module named 'adafruit_hid'"
**Solución:**
- Verifica que copiaste la carpeta completa `adafruit_hid/` a `CIRCUITPY/lib/`
- Descarga el bundle correcto (matching con tu versión de CircuitPython)
- Lista el contenido de `CIRCUITPY/lib/` para verificar

### El encoder no responde
**Solución:**
- Verifica conexiones: DT→GP2, CLK→GP3
- Comprueba alimentación: **3.3V** (NO 5V)
- Verifica en la consola serial si detecta movimiento
- Ajusta `ENCODER_DIVISOR` en `code.py` (línea 48)

### Los botones no funcionan
**Solución:**
- Verifica que están conectados a GND (usando pull-up interno)
- Comprueba los pines: BTN1→GP5, BTN2→GP6, etc.
- Presiona firmemente (los botones necesitan buen contacto)

### No envía teclas a Photoshop
**Solución:**
- Verifica que Photoshop está **enfocado** (ventana activa)
- Prueba primero en **Notepad** para confirmar que envía teclas
- En Mac: Ve a Preferencias → Seguridad → Accesibilidad → Permitir acceso

### LEDs no encienden
**Solución:**
- Verifica que `LEDS_ENABLED = True` en el código
- Comprueba resistencias (220Ω recomendado)
- Verifica polaridad del LED (ánodo al pin, cátodo a GND)
- Desconecta LEDs temporalmente para probar funcionalidad básica

---

## 🔄 Actualizar Firmware

### Método 1: Edición Directa (Rápido)
1. Edita `CIRCUITPY/code.py` con cualquier editor
2. Guarda el archivo
3. El Pico se reiniciará automáticamente

### Método 2: Reinstalación Completa
1. Mantén BOOTSEL y conecta USB (modo RPI-RP2)
2. Copia nuevo `.uf2` (si actualizas CircuitPython)
3. Copia nuevos archivos `code.py` y `boot.py`

---

## 📚 Herramientas Útiles

### Editores Recomendados

#### Thonny (Recomendado para principiantes)
- Descarga: https://thonny.org/
- Características:
  - Consola serial integrada
  - Explorador de archivos del Pico
  - Depuración paso a paso
  - Auto-detección del Pico

#### Mu Editor (Sencillo)
- Descarga: https://codewith.mu/
- Características:
  - Interfaz minimalista
  - Consola serial integrada
  - Modo CircuitPython específico

#### VSCode (Avanzado)
- Descarga: https://code.visualstudio.com/
- Extensiones:
  - "Python"
  - "CircuitPython"
  - Consola serial con PuTTY o similar

### Consola Serial

#### Windows
**PuTTY:**
1. Descarga: https://www.putty.org/
2. Connection Type: Serial
3. Serial Line: COMx (buscar en Device Manager)
4. Speed: 115200

#### Mac/Linux
**screen:**
```bash
# Encontrar puerto
ls /dev/tty.*

# Conectar
screen /dev/tty.usbmodemXXXX 115200
```

---

## 🎓 Recursos de Aprendizaje

### CircuitPython
- Guía oficial: https://learn.adafruit.com/welcome-to-circuitpython
- Documentación: https://docs.circuitpython.org/
- Ejemplos: https://learn.adafruit.com/category/circuitpython

### USB HID
- Tutorial HID: https://learn.adafruit.com/custom-hid-devices-in-circuitpython
- Códigos de teclas: https://docs.circuitpython.org/projects/hid/en/latest/api.html

### Pi Pico
- Get Started: https://www.raspberrypi.com/documentation/microcontrollers/
- Datasheet: https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf

---

## ✅ Checklist de Verificación

Antes de considerar la instalación completa:

### Software
- [ ] CircuitPython instalado (aparece CIRCUITPY)
- [ ] Librería `adafruit_hid` en `CIRCUITPY/lib/`
- [ ] Archivos `code.py` y `boot.py` copiados
- [ ] Consola serial muestra mensajes de inicio

### Hardware
- [ ] Encoder conectado (GP2, GP3, GP4)
- [ ] 4 botones conectados (GP5-8)
- [ ] LEDs conectados (opcional, GP9-13)
- [ ] Alimentación correcta (3.3V para encoder)

### Funcionalidad
- [ ] Giro del encoder envía `[` y `]`
- [ ] BTN1-4 cambian de SET
- [ ] BTN0 envía teclas
- [ ] LEDs se encienden según SET activo (si están habilitados)

---

## 🎉 ¡Instalación Completada!

Tu Encoder Controller con Pi Pico está listo para usar.

**Próximos pasos:**
1. Personaliza `code.py` con tus propios atajos
2. Prueba en Photoshop
3. Ajusta sensibilidad del encoder
4. Agrega más funcionalidades

---

**Encoder Controller - Pi Pico Edition**  
Guía de Instalación v1.0  
Fecha: 06/11/2025
