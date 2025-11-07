# �️ Encoder Controller - Photoshop HID Controller

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Arduino](https://img.shields.io/badge/Arduino-Nano-00979D.svg)](https://www.arduino.cc/)
[![CircuitPython](https://img.shields.io/badge/CircuitPython-8.x-blueviolet.svg)](https://circuitpython.org/)

**Controlador físico personalizable para Adobe Photoshop** con encoder rotativo y botones programables. Controla propiedades de color, opacidad, brillo, saturación y más directamente desde un dispositivo hardware.

![Status](https://img.shields.io/badge/Status-Stable-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6.svg)

## 🚀 **Doble Implementación**
- ✅ **Arduino Nano**: Completo y funcional (Ideal para prototipos)
- 🚧 **Raspberry Pi Pico**: USB HID nativo (En desarrollo - Ideal para producción)

---

## ✨ Características Principales

### 🎛️ **Sistema de SETS Personalizables**
- **4 SETS configurables** (A, B, C, D) con colores únicos
- **Propiedades ilimitadas** por SET
- **Editor gráfico** para personalización sin código
- **Cambio rápido** entre SETS con botones físicos

### 🔧 **Control Inteligente**
- **Encoder rotatorio** con detección de dirección
- **BTN0**: Clic corto/largo con funciones programables
- **BTN1-4**: Cambio de SET instantáneo
- **LEDs individuales** para cada botón

### 🎨 **Configuración Predeterminada**

#### SET A - COLOR PICKER (Naranja 🎨)
- 🎨 **HUE**: Modificar matiz del color
- 🌈 **SATURACIÓN**: Ajustar saturación
- 💡 **LUMINOSIDAD**: Controlar brillo

#### SET B - PROPIEDADES PINCEL (Verde 🖌️)
- 🔧 **TAMAÑO**: Ajustar tamaño de pincel
- 👻 **OPACIDAD**: Modificar opacidad
- 🌊 **FLUJO**: Controlar flujo del pincel

#### SET C - ZOOM CONTROL (Azul 🔍)
- 🔍 **ZOOM**: In/Out con encoder
- 💯 **BTN0 corto**: Zoom 100%
- 🖥️ **BTN0 largo**: Ajustar a pantalla

#### SET D - DISPONIBLE (Rosa ⚙️)
- Listo para tus funciones personalizadas

---

## 📦 Instalación Rápida

### Opción 1: Portable (Recomendado)
1. Descarga la carpeta `portable/`
2. Ejecuta `EncoderController-Portable.exe`
3. Conecta tu Arduino
4. ¡Listo!

### Opción 2: Desde Código
```bash
# Instalar dependencias
pip install pyserial pyautogui pywin32 pillow

# Ejecutar
python app.py
```

---

## 🎯 Hardware Requerido

### Componentes
- **Arduino Nano** (o compatible)
- **Encoder Rotatorio** con switch (KY-040 o similar)
- **4 Pulsadores** externos
- **5 LEDs** (1 general + 4 individuales)
- **Resistencias** 220Ω para LEDs

### Conexiones
```
Encoder:
  DT  → D2
  CLK → D3
  SW  → D4 (BTN0)

Pulsadores:
  BTN1 → D5
  BTN2 → D6
  BTN3 → D7
  BTN4 → D8

LEDs:
  General → A1
  LED1 → D9  (BTN1)
  LED2 → D10 (BTN2)
  LED3 → D11 (BTN3)
  LED4 → D12 (BTN4)
```

Ver `CONEXIONES_LED.md` para detalles completos.

---

## ⚙️ Personalización

### Editor Gráfico
1. Ejecuta la aplicación
2. Haz clic en **"⚙️ Editor"**
3. Personaliza SETS, propiedades e iconos
4. Guarda y reinicia

![Editor Preview]

### Configuración Manual
Edita `config.json`:
```json
{
  "tool_sets": {
    "0": {
      "letter": "A",
      "color": "#ff6b00",
      "name": "MI SET PERSONALIZADO",
      "properties": [
        {
          "name": "MI FUNCIÓN",
          "icon": "✨",
          "action": "modify_hue",
          "increment": 10
        }
      ]
    }
  }
}
```

Ver `CONFIGURACION.md` para documentación completa.

---

## 🚀 Uso

### Conectar
1. Carga `arduino controller.ino` en tu Arduino
2. Ejecuta `app.py` o el portable
3. Selecciona el puerto COM
4. Haz clic en **"Conectar"**

### Controles Básicos
- **BTN1-4**: Cambiar entre SETS (A, B, C, D)
- **BTN0**: 
  - **Clic corto**: Cambiar propiedad / Acción 1
  - **Clic largo** (500ms): Acción 2
- **Encoder**: Girar para modificar la propiedad activa

### LEDs
- **LED General**: Feedback de acciones
- **LEDs 1-4**: Indican SET activo

---

## 📁 Estructura del Proyecto

```
encoder controller/
│
├── app.py                      # Aplicación principal
├── config.json                 # Configuración personalizable
├── config_editor.py            # Editor gráfico de configuración
├── arduino controller.ino      # Firmware Arduino
│
├── scripts/                    # Scripts JSX para Photoshop
│   ├── changeHue.jsx
│   ├── changeSaturation.jsx
│   ├── changeBrightness.jsx
│   └── changeOpacity.jsx
│
├── portable/                   # Versión portable ejecutable
│   ├── EncoderController-Portable.exe
│   ├── config.json
│   ├── scripts/
│   └── ...
│
├── CONFIGURACION.md           # Guía de personalización
├── CONEXIONES_LED.md          # Esquema de conexiones
├── ESTADO_PROYECTO.md         # Estado del proyecto
├── NUEVA_LOGICA.md            # Documentación de la lógica
└── DISTRIBUCION.md            # Guía de distribución
```

---

## 🎨 Scripts Disponibles

### Desarrollo
- `python app.py` - Ejecutar aplicación
- `python config_editor.py` - Abrir editor
- `dependencias.bat` - Instalar dependencias

### Distribución
- `crear_portable.bat` - Crear ejecutable portable
- `crear_instalador.bat` - Crear instalador profesional
- `crear_paquete.bat` - Empaquetar código fuente
- `actualizar_portable.bat` - Actualizar config en portable

---

## 🔧 Acciones Disponibles

### Color
- `modify_hue` - Modificar matiz
- `modify_saturation` - Modificar saturación
- `modify_brightness` - Modificar luminosidad

### Pincel
- `modify_brush_size` - Tamaño de pincel
- `modify_brush_opacity` - Opacidad de pincel
- `modify_brush_flow` - Flujo de pincel
- `modify_brush_hardness` - Dureza de pincel

### Herramientas
- `activate_brush_tool` - Activar pincel (B)
- `activate_eraser_tool` - Activar borrador (E)

### Zoom
- `modify_zoom` - Zoom In/Out
- `zoom_100_percent` - Zoom 100%
- `zoom_fit_screen` - Ajustar a pantalla

### Capas
- `modify_color_opacity` - Opacidad de capa

Ver `CONFIGURACION.md` para lista completa.

---

## 🛠️ Requisitos

### Software
- Windows 7/8/10/11 (64-bit)
- Adobe Photoshop CC/2020/2021/2022+
- Python 3.7+ (solo para desarrollo)

### Python (Desarrollo)
```bash
pip install pyserial pyautogui pywin32 pillow
```

### Arduino
- Arduino IDE 1.8.x o 2.x
- Librerías: Ninguna (código nativo)

---

## 📚 Documentación

- 📖 **[CONFIGURACION.md](CONFIGURACION.md)** - Guía completa de personalización
- 🔌 **[CONEXIONES_LED.md](CONEXIONES_LED.md)** - Esquema de hardware
- 📊 **[ESTADO_PROYECTO.md](ESTADO_PROYECTO.md)** - Estado actual
- 🧠 **[NUEVA_LOGICA.md](NUEVA_LOGICA.md)** - Arquitectura del sistema
- 📦 **[DISTRIBUCION.md](DISTRIBUCION.md)** - Crear instaladores

---

## 🐛 Solución de Problemas

### Arduino no conecta
- Verifica que el puerto COM es correcto
- Asegúrate de que el firmware está cargado
- Cierra otras aplicaciones que usen el puerto

### Scripts no funcionan en Photoshop
- Verifica que la carpeta `scripts/` existe
- Asegúrate de que Photoshop está ejecutándose
- Comprueba que los scripts JSX son válidos

### Configuración no se carga
- Verifica que `config.json` existe
- Valida la sintaxis JSON en jsonlint.com
- Revisa la consola para mensajes de error

### El editor no abre
```bash
python config_editor.py
```

---

## 🎓 Tutoriales

### Crear tu Primer SET Personalizado
1. Abre el editor: **"⚙️ Editor"**
2. Selecciona **SET D**
3. Cambia el nombre: "MI WORKFLOW"
4. Cambia el color: Elige tu favorito
5. Agrega propiedades:
   - Haz clic en **"➕ Agregar"**
   - Define nombre, icono y acción
   - Ajusta el incremento
6. Guarda y reinicia

### Ajustar Sensibilidad del Encoder
En `config.json`, cambia los valores de `increment`:
- **Más preciso**: Valores bajos (1-3)
- **Más rápido**: Valores altos (10-20)

---

## 🚀 Roadmap

### v2.1 ✅ (Actual)
- ✅ Sistema de SETS personalizables
- ✅ Editor gráfico de configuración
- ✅ Clic corto/largo en BTN0
- ✅ LEDs individuales por botón
- ✅ Configuración JSON

### v2.2 (Planeado)
- 🔄 Perfiles de configuración múltiples
- 🔄 Macros personalizables
- 🔄 Soporte para más aplicaciones

### v3.0 (Futuro)
- 🔮 Hardware USB HID nativo (RP2040)
- 🔮 Aplicación multiplataforma (Windows/Mac)
- 🔮 Plugin UXP para Photoshop

---

## 🤝 Contribuciones

Este es un proyecto personal, pero sugerencias y mejoras son bienvenidas.

### ¿Encontraste un bug?
Documenta:
1. Qué estabas haciendo
2. Qué esperabas
3. Qué sucedió
4. Tu configuración (`config.json`)

---

## 📄 Licencia

Este proyecto es de uso personal y educativo.

**Componentes utilizados:**
- Arduino (Open Source)
- Python + librerías (Varias licencias open source)
- Adobe Photoshop (Licencia comercial requerida)

---

## 🌟 Características Destacadas

### 🎯 Precisión
Encoder de alta calidad con anti-rebote por software (2ms)

### ⚡ Velocidad
Respuesta instantánea (<50ms) para fluidez profesional

### 🎨 Flexibilidad
Configura cada aspecto sin tocar código

### 💡 Inteligencia
Detección de clic corto/largo automática

### 🔄 Extensibilidad
Agrega tus propias funciones fácilmente

---

## 📞 Soporte

### Documentación
Ver la carpeta de documentos `.md` para guías detalladas.

### Problemas Comunes
Revisa la sección **🐛 Solución de Problemas** arriba.

### Actualizaciones
Mantén `config.json` al actualizar el ejecutable.

---

## 🎉 Agradecimientos

- Comunidad Arduino por el hardware accesible
- Adobe por la API de scripts en Photoshop
- Comunidad Python por las excelentes librerías

---

## 📊 Estadísticas del Proyecto

- **Líneas de código**: ~2,500+
- **Archivos**: 25+
- **Documentación**: 1,500+ líneas
- **Configuraciones**: Ilimitadas
- **Acciones**: 10+ funciones integradas

---

**Encoder Controller v2.1** - Hecho con ❤️ para artistas digitales

**Última actualización**: 06/11/2025

---

### 🚀 ¡Empieza ahora!

```bash
# Desarrollo
python app.py

# Portable
portable\EncoderController-Portable.exe

# Personalizar
python config_editor.py
```

**¡Feliz creación! 🎨**
