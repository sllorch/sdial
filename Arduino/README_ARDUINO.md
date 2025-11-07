# 🎮 Encoder Controller - Versión Arduino

## 📋 Descripción

Implementación del Encoder Controller usando **Arduino Nano** como controlador de hardware.

---

## 🔧 Hardware

### Microcontrolador
- **Arduino Nano** (ATmega328P)
- **USB Mini-B** para conexión serial
- **5V / 16MHz**

### Componentes
- 1x Encoder Rotatorio (KY-040 o similar)
- 5x Botones (1 integrado en encoder + 4 externos)
- 5x LEDs (1 general + 4 individuales)
- 5x Resistencias 220Ω

### Pines Utilizados
```
Encoder:
  DT  → D2
  CLK → D3
  SW  → D4 (BTN0)

Botones:
  BTN1 → D5
  BTN2 → D6
  BTN3 → D7
  BTN4 → D8

LEDs:
  General → A1
  LED1 → D9
  LED2 → D10
  LED3 → D11
  LED4 → D12
```

Ver `CONEXIONES_LED.md` para esquema completo.

---

## 🚀 Instalación

### 1. Cargar Firmware
```arduino
1. Abre Arduino IDE
2. Abre "arduino controller.ino"
3. Selecciona placa: Arduino Nano
4. Selecciona puerto COM
5. Sube el sketch
```

### 2. Instalar Dependencias Python
```bash
# Windows
.\dependencias.bat

# O manualmente
pip install pyserial pyautogui pywin32
```

### 3. Ejecutar Aplicación
```bash
# Windows
.\programa.bat

# O manualmente
python app.py
```

---

## 📦 Archivos

```
Arduino/
├── arduino controller.ino    # Firmware Arduino
├── app.py                     # Aplicación Python
├── config.json               # Configuración personalizable
├── config_editor.py          # Editor gráfico
├── scripts/                  # Scripts JSX para Photoshop
├── CONEXIONES_LED.md         # Esquema de conexiones
├── dependencias.bat          # Instalar dependencias
├── programa.bat              # Ejecutar aplicación
└── README_ARDUINO.md         # Este archivo
```

---

## ⚙️ Características

### ✅ Ventajas
- ✅ **Económico**: Arduino Nano ~$3-5 USD
- ✅ **Simple**: Fácil de programar y modificar
- ✅ **Compatible**: Drivers automáticos en Windows 10+
- ✅ **Extensible**: Fácil agregar más componentes

### ⚠️ Limitaciones
- ⚠️ **No Plug & Play**: Requiere seleccionar puerto COM
- ⚠️ **Drivers**: Puede requerir CH340 driver en algunos sistemas
- ⚠️ **Serial**: Comunicación por puerto serial (latencia ~10ms)
- ⚠️ **No HID nativo**: No se detecta como dispositivo USB estándar

---

## 🔌 Comunicación Serial

### Protocolo
```
Arduino → PC:
  READY                    # Al iniciar
  ENCODER:1                # Encoder girado derecha
  ENCODER:-1               # Encoder girado izquierda
  BTN:0                    # Botón presionado
  BTN_RELEASE:0            # Botón liberado

PC → Arduino:
  LED:ON                   # Encender LED general
  LED:OFF                  # Apagar LED general
  LED_BTN:1:ON             # Encender LED específico
  LED_BTN:ALL_OFF          # Apagar todos los LEDs
  PING                     # Verificar conexión
```

### Configuración
- **Baud Rate**: 9600
- **Data Bits**: 8
- **Parity**: None
- **Stop Bits**: 1

---

## 🎯 Configuración

### Sistema Personalizable
El sistema usa **config.json** para definir SETS y propiedades:

```json
{
  "tool_sets": {
    "0": {
      "letter": "A",
      "color": "#ff6b00",
      "name": "COLOR PICKER",
      "properties": [...]
    }
  }
}
```

### Editor Gráfico
```bash
python config_editor.py
```

O desde la aplicación: **"⚙️ Editor"**

---

## 🐛 Solución de Problemas

### Arduino no detectado
1. Instala driver CH340: https://learn.sparkfun.com/tutorials/how-to-install-ch340-drivers
2. Verifica en "Administrador de Dispositivos"
3. Prueba con otro cable USB

### Puerto COM incorrecto
1. Desconecta el Arduino
2. Abre "Administrador de Dispositivos" → "Puertos COM"
3. Reconecta el Arduino
4. Observa qué puerto aparece

### Encoder no responde
1. Verifica conexiones DT→D2, CLK→D3
2. Comprueba que el encoder tiene alimentación
3. Prueba girar más despacio

### LEDs no encienden
1. Verifica polaridad (ánodo→Pin, cátodo→GND)
2. Comprueba resistencias (220Ω recomendado)
3. Usa "🧪 Test LEDs" en la aplicación

---

## 📊 Rendimiento

### Latencia
- **Encoder**: ~2ms debounce
- **Botones**: ~50ms debounce
- **Serial**: ~10ms por comando
- **Total**: ~15-60ms (aceptable para control manual)

### Consumo
- **Arduino Nano**: ~20mA
- **5 LEDs**: ~100mA (20mA × 5)
- **Total**: ~120mA (alimentado por USB)

---

## 🔄 Actualizar Firmware

1. Modifica `arduino controller.ino`
2. Sube el nuevo sketch
3. Reinicia la aplicación Python
4. Verifica en la consola: `INFO:Arduino Nano - Photoshop Controller v2.1`

---

## 📚 Documentación Adicional

Ver documentación en la raíz del proyecto:
- `README.md` - Documentación general
- `CONFIGURACION.md` - Sistema de configuración
- `INICIO_RAPIDO.md` - Guía de inicio
- `ESTADO_PROYECTO.md` - Estado actual

---

## 🚀 Migración a Pi Pico

Para una versión más profesional, considera migrar a **Raspberry Pi Pico**:

### Ventajas del Pi Pico:
- ✅ **USB HID nativo** (Plug & Play)
- ✅ **Más rápido** (RP2040 @ 133MHz)
- ✅ **Más memoria** (264KB RAM)
- ✅ **CircuitPython/MicroPython** disponible
- ✅ **Mismo precio** (~$4-5 USD)

Ver carpeta `Pi_Pico/` para la nueva implementación.

---

**Encoder Controller - Arduino Edition**  
Versión: 2.1  
Fecha: 06/11/2025
