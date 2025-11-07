# 🚀 Encoder Controller - Raspberry Pi Pico (RP2040)

## 📋 Descripción

Implementación **profesional** del Encoder Controller usando **Raspberry Pi Pico** con RP2040.

Esta versión utiliza **USB HID nativo**, lo que significa **Plug & Play** sin necesidad de drivers o selección de puerto COM.

---

## ✨ Ventajas sobre Arduino

| Característica | Arduino Nano | Pi Pico (RP2040) |
|---------------|--------------|------------------|
| **Precio** | $3-5 USD | $4-5 USD |
| **Procesador** | ATmega328P @ 16MHz | RP2040 @ 133MHz |
| **RAM** | 2KB | 264KB |
| **Flash** | 32KB | 2MB |
| **USB** | Serial (CH340) | HID Nativo |
| **Plug & Play** | ❌ No | ✅ Sí |
| **Drivers** | ⚠️ Necesarios | ✅ No requiere |
| **Latencia** | ~15ms | <5ms |
| **Multicore** | ❌ No | ✅ Sí (Dual Core) |
| **PIO** | ❌ No | ✅ 8 State Machines |

---

## 🎯 Características Principales

### USB HID Nativo
- ✅ **Plug & Play**: Se detecta como teclado/mouse estándar
- ✅ **Sin drivers**: Funciona en Windows, Mac, Linux
- ✅ **Sin configuración**: No requiere seleccionar puerto COM
- ✅ **Baja latencia**: <5ms de respuesta

### Hardware Mejorado
- ✅ **Dual Core**: Un core para encoder, otro para botones
- ✅ **PIO (Programmable I/O)**: Lectura de encoder por hardware
- ✅ **264KB RAM**: Suficiente para buffers y funciones complejas
- ✅ **2MB Flash**: Espacio para firmware extenso

### Software Flexible
- ✅ **CircuitPython**: Fácil de programar
- ✅ **MicroPython**: Alternativa ligera
- ✅ **C/C++**: Máximo rendimiento
- ✅ **Arduino IDE**: Compatible con Arduino framework

---

## 🔧 Hardware

### Componentes
- 1x **Raspberry Pi Pico** (RP2040)
- 1x **Encoder Rotatorio** (KY-040 o similar)
- 5x **Botones** (1 integrado + 4 externos)
- 5x **LEDs** (opcional, para feedback)
- 5x **Resistencias** 220Ω (para LEDs)

### Pines Propuestos
```
Encoder:
  DT  → GP2
  CLK → GP3
  SW  → GP4 (BTN0)

Botones:
  BTN1 → GP5
  BTN2 → GP6
  BTN3 → GP7
  BTN4 → GP8

LEDs (opcional):
  General → GP9
  LED1 → GP10
  LED2 → GP11
  LED3 → GP12
  LED4 → GP13

Alimentación:
  3.3V → Encoder (VCC)
  GND  → GND común
```

---

## 📦 Estructura del Proyecto

```
Pi_Pico/
├── firmware/
│   ├── circuitpython/
│   │   ├── code.py              # Código principal CircuitPython
│   │   ├── lib/                 # Librerías necesarias
│   │   └── boot.py              # Configuración de inicio
│   │
│   ├── micropython/
│   │   ├── main.py              # Código principal MicroPython
│   │   └── config.py            # Configuración
│   │
│   └── arduino_cpp/
│       └── encoder_hid.ino      # Firmware Arduino (C++)
│
├── pc_app/
│   ├── app.py                   # Aplicación Python (opcional)
│   └── config.json              # Configuración
│
├── docs/
│   ├── PINOUT.md                # Esquema de pines
│   ├── INSTALACION.md           # Guía de instalación
│   └── PROTOCOLO_HID.md         # Protocolo USB HID
│
└── README_PICO.md               # Este archivo
```

---

## 🚀 Opciones de Implementación

### Opción 1: CircuitPython (Recomendado para principiantes)
```python
import board
import digitalio
import rotaryio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

# Configuración simple
encoder = rotaryio.IncrementalEncoder(board.GP2, board.GP3)
keyboard = Keyboard(usb_hid.devices)

# Enviar teclas directamente
keyboard.press(Keycode.LEFT_BRACKET)
```

**✅ Ventajas:**
- Fácil de programar
- Muchas librerías disponibles
- Depuración por USB serial
- Hot-reload de código

### Opción 2: MicroPython (Balance)
```python
from machine import Pin
import utime

# Lectura directa de pines
encoder_dt = Pin(2, Pin.IN, Pin.PULL_UP)
encoder_clk = Pin(3, Pin.IN, Pin.PULL_UP)

# Lógica personalizada
if encoder_clk.value() != encoder_dt.value():
    print("Derecha")
```

**✅ Ventajas:**
- Más control que CircuitPython
- Menor consumo de memoria
- Mejor rendimiento

### Opción 3: Arduino (C++) (Máximo rendimiento)
```cpp
#include <Keyboard.h>
#include <Encoder.h>

Encoder myEnc(2, 3);

void setup() {
  Keyboard.begin();
}

void loop() {
  long position = myEnc.read();
  if (position != 0) {
    Keyboard.press('[');
    Keyboard.release('[');
  }
}
```

**✅ Ventajas:**
- Máximo rendimiento
- Librerías Arduino disponibles
- Control total del hardware

---

## 📥 Instalación

### 1. Instalar Firmware Base

#### CircuitPython (Recomendado):
1. Descarga CircuitPython para Pi Pico: https://circuitpython.org/board/raspberry_pi_pico/
2. Mantén presionado BOOTSEL en el Pico
3. Conecta el Pico al PC (aparecerá como RPI-RP2)
4. Copia el archivo `.uf2` al Pico
5. El Pico se reiniciará como `CIRCUITPY`

#### MicroPython:
1. Descarga MicroPython: https://micropython.org/download/rp2-pico/
2. Usa Thonny IDE para flashear
3. Copia `main.py` al Pico

#### Arduino:
1. Instala Arduino IDE 2.x
2. Agrega soporte para Pi Pico en Board Manager
3. Instala librería `TinyUSB`
4. Sube el sketch

### 2. Instalar Código

```bash
# CircuitPython
cp firmware/circuitpython/code.py /Volumes/CIRCUITPY/
cp -r firmware/circuitpython/lib/ /Volumes/CIRCUITPY/

# MicroPython
# Usar Thonny o ampy para copiar archivos

# Arduino
# Subir desde Arduino IDE
```

---

## 🎮 Modos de Operación

### Modo 1: HID Directo (Sin PC App)
El Pico envía teclas directamente a Photoshop:
- **Encoder**: `[` y `]` para tamaño
- **BTN1**: `B` para pincel
- **BTN2**: `E` para borrador
- **BTN0**: Teclas numéricas

**✅ Ventaja**: No requiere aplicación en PC  
**⚠️ Limitación**: Funcionalidad fija

### Modo 2: HID + PC App (Flexible)
El Pico envía comandos HID personalizados, la app Python interpreta:
- **Encoder**: Comando `ENCODER:1` o `ENCODER:-1`
- **Botones**: Comando `BTN:0`, `BTN:1`, etc.
- **App Python**: Ejecuta scripts JSX en Photoshop

**✅ Ventaja**: Configuración personalizable  
**⚠️ Limitación**: Requiere app Python ejecutándose

### Modo 3: Híbrido (Recomendado)
Combina ambos modos:
- **Sin app**: Funciones básicas predefinidas
- **Con app**: Funciones avanzadas y personalizables

---

## 🔌 Protocolo USB HID

### HID Keyboard
El Pico se presenta como teclado USB:
```python
# CircuitPython
keyboard.press(Keycode.LEFT_BRACKET)  # [
keyboard.release(Keycode.LEFT_BRACKET)
```

### HID Consumer Control
Para multimedia y controles especiales:
```python
# CircuitPython
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode

cc = ConsumerControl(usb_hid.devices)
cc.send(ConsumerControlCode.VOLUME_INCREMENT)
```

### HID Custom (Avanzado)
Descriptor personalizado para comunicación bidireccional:
```python
# Definir descriptor HID personalizado
# Permite enviar/recibir datos arbitrarios
```

---

## 🎨 Mapeo de Teclas para Photoshop

### SET A - Color
- **Encoder Derecha**: Aumentar HUE (script JSX custom)
- **Encoder Izquierda**: Disminuir HUE
- **BTN0**: Cambiar entre HUE/SAT/LUM

### SET B - Pincel
- **Encoder Derecha**: `]` (aumentar tamaño)
- **Encoder Izquierda**: `[` (disminuir tamaño)
- **BTN0**: Cambiar entre Tamaño/Opacidad/Flujo

### SET C - Zoom
- **Encoder Derecha**: `Ctrl+Plus` (zoom in)
- **Encoder Izquierda**: `Ctrl+Minus` (zoom out)
- **BTN0 corto**: `Ctrl+1` (100%)
- **BTN0 largo**: `Ctrl+0` (ajustar)

---

## ⚙️ Configuración

### Hardware
Editar `firmware/circuitpython/config.py`:
```python
# Pines
ENCODER_DT = 2
ENCODER_CLK = 3
ENCODER_SW = 4

# Debounce
ENCODER_DEBOUNCE = 2  # ms
BUTTON_DEBOUNCE = 50  # ms

# Sensibilidad
ENCODER_STEPS_PER_NOTCH = 4
```

### Mapeo de Teclas
Editar `firmware/circuitpython/keymap.py`:
```python
KEYMAP = {
    "SET_A": {
        "encoder_cw": Keycode.RIGHT_BRACKET,
        "encoder_ccw": Keycode.LEFT_BRACKET,
        "btn0": Keycode.B
    },
    # ...
}
```

---

## 🐛 Solución de Problemas

### Pi Pico no detectado
1. Verifica cable USB (debe ser data, no solo carga)
2. Mantén BOOTSEL presionado al conectar
3. Instala drivers RP2040 (Windows 7/8)

### Código no carga
1. Verifica sintaxis Python
2. Revisa mensajes en serial console (Thonny/PuTTY)
3. Prueba con código ejemplo simple

### Encoder no responde
1. Verifica pines (GP2, GP3)
2. Comprueba alimentación 3.3V
3. Ajusta ENCODER_STEPS_PER_NOTCH

### No envía teclas a Photoshop
1. Verifica que Photoshop está enfocado
2. Prueba en Notepad primero
3. Revisa permisos de accesibilidad (Mac)

---

## 📊 Rendimiento

### Latencia
- **Encoder**: <2ms (lectura por PIO)
- **Botones**: <5ms
- **USB HID**: <1ms
- **Total**: <5ms (profesional)

### Consumo
- **Pi Pico**: ~30mA en operación
- **LEDs**: ~100mA (5 × 20mA)
- **Total**: ~130mA (alimentado por USB)

---

## 🔄 Roadmap

### v1.0 (Actual)
- [x] Estructura de carpetas
- [x] README completo
- [ ] Firmware CircuitPython básico
- [ ] Firmware MicroPython
- [ ] Firmware Arduino

### v1.1
- [ ] HID Keyboard completo
- [ ] Mapeo de teclas configurable
- [ ] LEDs de feedback
- [ ] Detección de clic corto/largo

### v1.2
- [ ] HID Consumer Control
- [ ] Múltiples SETS configurables
- [ ] Almacenamiento de configuración en flash
- [ ] Modo sleep/wake

### v2.0
- [ ] HID Custom descriptor
- [ ] Comunicación bidireccional
- [ ] PC App opcional para configuración
- [ ] Web UI para configuración (WebUSB)

---

## 📚 Recursos

### Documentación Oficial
- **Pi Pico**: https://www.raspberrypi.com/documentation/microcontrollers/
- **RP2040 Datasheet**: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
- **CircuitPython**: https://docs.circuitpython.org/
- **MicroPython**: https://docs.micropython.org/en/latest/rp2/

### Librerías Útiles
- **Adafruit HID**: https://github.com/adafruit/Adafruit_CircuitPython_HID
- **Encoder**: https://github.com/miketeachman/micropython-rotary
- **TinyUSB (Arduino)**: https://github.com/hathach/tinyusb

### Tutoriales
- Get Started with Pi Pico: https://projects.raspberrypi.org/en/projects/getting-started-with-the-pico
- USB HID Tutorial: https://learn.adafruit.com/custom-hid-devices-in-circuitpython

---

## 🤝 Comparación con Arduino

| Aspecto | Arduino | Pi Pico |
|---------|---------|---------|
| **Facilidad de inicio** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Plug & Play** | ⭐ | ⭐⭐⭐⭐⭐ |
| **Rendimiento** | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Precio** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Documentación** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Versatilidad** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Profesionalidad** | ⭐⭐ | ⭐⭐⭐⭐⭐ |

**Recomendación**: 
- **Arduino**: Prototipos rápidos y aprendizaje
- **Pi Pico**: Producto final y uso profesional

---

## 🎯 Próximos Pasos

1. **Implementar firmware básico** en CircuitPython
2. **Probar HID Keyboard** con Photoshop
3. **Agregar detección de SETS** (BTN1-4)
4. **Implementar clic corto/largo** en BTN0
5. **Optimizar latencia** con PIO y dual-core
6. **Documentar protocolo** completo

---

**Encoder Controller - Pi Pico Edition**  
Versión: 1.0 (En Desarrollo)  
Fecha: 06/11/2025

**🚀 Preparado para desarrollo profesional**
