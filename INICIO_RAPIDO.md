# 🚀 INICIO RÁPIDO - Encoder Controller

**5 minutos para empezar a usar tu controlador**

---

## 📦 Paso 1: Verificar que tienes todo

### ✅ Hardware
- [ ] Arduino Nano conectado al PC
- [ ] Encoder rotatorio conectado
- [ ] 4 botones externos conectados
- [ ] LEDs instalados y funcionando

### ✅ Software  
- [ ] Windows 7+ (64-bit)
- [ ] Adobe Photoshop instalado
- [ ] Archivo ejecutable o Python instalado

---

## ⚡ Paso 2: Primera Conexión (2 minutos)

### Si tienes el EJECUTABLE PORTABLE:
1. Abre la carpeta `portable/`
2. **Doble clic** en `EncoderController-Portable.exe`
3. Listo! ✅

### Si tienes el CÓDIGO FUENTE:
```bash
# Instalar dependencias (solo primera vez)
pip install pyserial pyautogui pywin32

# Ejecutar
python app.py
```

---

## 🔌 Paso 3: Conectar Arduino (30 segundos)

1. **Carga el firmware** en tu Arduino:
   - Abre Arduino IDE
   - Carga `arduino controller.ino`
   - Espera a que termine

2. **En la aplicación**:
   - Selecciona tu **puerto COM** (ej: COM3)
   - Haz clic en **"Conectar"**
   - Espera el mensaje: **"● Conectado"** ✅

---

## 🎮 Paso 4: Probar Controles (1 minuto)

### Test de LEDs
Haz clic en **"🧪 Test LEDs"** para verificar que todo funciona.

Deberías ver:
- Los LEDs parpadean uno por uno
- Mensajes en la consola

### Test de Botones
Presiona **BTN1, BTN2, BTN3, BTN4**:
- Cada LED correspondiente debe encenderse
- La aplicación cambia de SET

### Test de Encoder
Gira el encoder:
- El LED general parpadea
- En Photoshop, algo debería cambiar

---

## 🎨 Paso 5: Usar en Photoshop (1 minuto)

### 1. Abre Photoshop
- Crea un documento nuevo
- Selecciona la herramienta **Pincel** (B)

### 2. Prueba el SET A (Color)
- Presiona **BTN1** (LED naranja)
- **Gira el encoder**: Cambia el HUE del color
- **BTN0 corto**: Cambia entre HUE/SAT/LUM

### 3. Prueba el SET B (Pincel)
- Presiona **BTN2** (LED verde)
- **Gira el encoder**: Cambia el tamaño del pincel
- **BTN0 corto**: Cambia entre Tamaño/Opacidad/Flujo

### 4. Prueba el SET C (Zoom)
- Presiona **BTN3** (LED azul)
- **Gira el encoder**: Zoom in/out
- **BTN0 corto**: Zoom 100%
- **BTN0 largo** (mantén presionado): Ajustar a pantalla

---

## ✅ ¡Listo! Ya estás usando el controlador

---

## 🎯 Controles Rápidos

### Botones Físicos
```
BTN1 (D5) → SET A - Color Picker     🎨 LED Naranja
BTN2 (D6) → SET B - Propiedades      🖌️ LED Verde
BTN3 (D7) → SET C - Zoom Control     🔍 LED Azul
BTN4 (D8) → SET D - Disponible       ⚙️ LED Rosa

BTN0 (Switch Encoder):
  - Clic corto  (<500ms) → Cambiar propiedad / Acción 1
  - Clic largo  (≥500ms) → Acción especial 2
```

### Encoder
```
Girar Derecha → Incrementar
Girar Izquierda → Decrementar
```

---

## 🎨 Qué hace cada SET

### 🎨 SET A - COLOR PICKER (Naranja)
Controla el color del pincel:
- **Propiedad 1**: HUE (Matiz) ±10°
- **Propiedad 2**: SATURACIÓN ±5%
- **Propiedad 3**: LUMINOSIDAD ±5%

### 🖌️ SET B - PROPIEDADES PINCEL (Verde)
Controla el pincel activo:
- **Propiedad 1**: TAMAÑO ([ ])
- **Propiedad 2**: OPACIDAD (0-9)
- **Propiedad 3**: FLUJO (Shift+0-9)

### 🔍 SET C - ZOOM CONTROL (Azul)
Controla el zoom:
- **Encoder**: ZOOM IN/OUT ±5%
- **BTN0 corto**: Zoom 100% (Ctrl+1)
- **BTN0 largo**: Ajustar a pantalla (Ctrl+0)

### ⚙️ SET D - DISPONIBLE (Rosa)
Listo para que lo personalices con tus funciones favoritas.

---

## 🔧 Personalizar (OPCIONAL)

### Opción 1: Editor Gráfico (Fácil)
1. Haz clic en **"⚙️ Editor"** en la aplicación
2. Cambia colores, nombres, iconos
3. Guarda y reinicia

### Opción 2: Editar config.json (Avanzado)
1. Abre `config.json` con un editor de texto
2. Modifica los valores
3. Guarda y reinicia la aplicación

Ver **CONFIGURACION.md** para guía completa.

---

## 🐛 Problemas Comunes

### ❌ "No se encontró el puerto COM"
**Solución:**
1. Verifica que el Arduino está conectado
2. Haz clic en **"🔄"** para actualizar puertos
3. Selecciona el puerto correcto

### ❌ "Error al conectar"
**Solución:**
1. Cierra otras aplicaciones que usen el Arduino
2. Desconecta y vuelve a conectar el Arduino
3. Verifica que el firmware está cargado

### ❌ "Los scripts no funcionan en Photoshop"
**Solución:**
1. Asegúrate de que Photoshop está **abierto**
2. Verifica que la carpeta `scripts/` existe
3. Prueba en un documento abierto

### ❌ "El encoder no responde"
**Solución:**
1. Verifica las conexiones (DT→D2, CLK→D3)
2. Prueba girar más despacio
3. Revisa el LED general (debe parpadear)

### ❌ "Los LEDs no encienden"
**Solución:**
1. Haz clic en **"🧪 Test LEDs"**
2. Verifica las conexiones (D9-D12, A1)
3. Comprueba las resistencias (220Ω)

---

## 📚 Más Información

### Documentos Útiles
- **README.md** - Documentación completa
- **CONFIGURACION.md** - Guía de personalización
- **CONEXIONES_LED.md** - Esquema de hardware
- **NUEVA_LOGICA.md** - Cómo funciona internamente

### Videos y Tutoriales
(Próximamente)

---

## 💡 Consejos para Principiantes

### ✨ Empieza Simple
1. Usa la configuración predeterminada primero
2. Aprende los controles básicos
3. Personaliza poco a poco

### ✨ Practica con cada SET
Dedica 5 minutos a probar cada SET en Photoshop:
- **SET A**: Cambia colores de pincel
- **SET B**: Ajusta tamaño y opacidad
- **SET C**: Navega con zoom

### ✨ Usa los LEDs
Los LEDs te indican qué SET está activo:
- **Naranja** = Color
- **Verde** = Pincel
- **Azul** = Zoom
- **Rosa** = Disponible

### ✨ Memoriza BTN0
- **Clic corto**: Cambiar propiedad
- **Clic largo**: Acción especial

---

## 🎯 Workflow Recomendado

### Para Ilustración Digital
```
1. BTN2 (Verde) - Ajustar tamaño/opacidad
2. BTN1 (Naranja) - Cambiar colores
3. BTN3 (Azul) - Zoom para detalles
```

### Para Retoque Fotográfico
```
1. BTN3 (Azul) - Navegar la imagen
2. BTN2 (Verde) - Ajustar pinceles de retoque
3. BTN1 (Naranja) - Ajustar tonos
```

---

## 🎉 ¡Ya eres un experto!

Ahora que sabes lo básico, explora:
- **Personalización** con el editor
- **Acciones avanzadas** en config.json
- **Atajos de teclado** de Photoshop

---

## 🆘 ¿Necesitas Ayuda?

### Si algo no funciona:
1. Revisa la sección **🐛 Problemas Comunes** arriba
2. Consulta **README.md** para más detalles
3. Verifica las conexiones en **CONEXIONES_LED.md**

### Logs y Depuración:
La consola de la aplicación muestra todo lo que sucede.  
Revisa los mensajes de error para diagnóstico.

---

## 📊 Checklist de Verificación

### ✅ Todo Funciona Correctamente Si:
- [ ] La aplicación se conecta sin errores
- [ ] Los 4 botones cambian de SET
- [ ] Los LEDs se encienden al cambiar SET
- [ ] El encoder modifica valores en Photoshop
- [ ] BTN0 corto cambia de propiedad
- [ ] BTN0 largo ejecuta acciones especiales

### ❌ Si algo NO funciona:
Revisa **🐛 Problemas Comunes** o consulta la documentación completa.

---

## 🚀 Siguiente Paso: Personalización

Cuando domines los controles básicos, es hora de personalizar:

```bash
# Abrir el editor
python config_editor.py
```

O haz clic en **"⚙️ Editor"** en la aplicación.

Ver **CONFIGURACION.md** para guía completa.

---

**¡Disfruta tu Encoder Controller! 🎨✨**

---

**Encoder Controller v2.1** - Inicio Rápido  
Última actualización: 06/11/2025
