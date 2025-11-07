# 🎮 NUEVA LÓGICA DE CONTROL - Encoder Controller v3.0

## 📋 CAMBIOS PRINCIPALES

### **ANTES** (v2.x):
- BTN0: Cambiar entre SETS
- BTN1-4: Seleccionar función dentro del SET
- Encoder: Ajustar función seleccionada

### **AHORA** (v3.0):
- **BTN1-4**: Seleccionar SET (A, B, C, D)
- **BTN0**: Cambiar propiedad dentro del SET
- **Encoder**: Ajustar propiedad activa

---

## 🎛️ ESQUEMA DE CONTROL

### **Botones 1-4: SELECCIÓN DE SET**
```
BTN1 → SET A (Color Picker)
BTN2 → SET B (Propiedades Pincel)
BTN3 → SET C (Zoom)
BTN4 → SET D (Disponible)
```

### **Botón 0: CAMBIO DE PROPIEDAD**
Funciona diferente según el SET:

#### **SET A (Color Picker):**
Cada click de BTN0 cambia entre:
1. 🎨 HUE (Matiz)
2. 🌈 SATURACIÓN
3. 💡 LUMINOSIDAD
→ Vuelve a 1

#### **SET B (Propiedades Pincel):**
Cada click de BTN0 cambia entre:
1. 🔧 TAMAÑO
2. 👻 OPACIDAD
3. 🌊 FLUJO
→ Vuelve a 1

#### **SET C (Zoom):**
- **Click simple**: Zoom al 100%
- **Doble click**: Ajustar a pantalla
- **Encoder**: Zoom in/out (siempre activo)

### **Encoder Rotativo:**
- Ajusta el valor de la **propiedad actualmente activa**
- En SET C: Zoom in/out (sin necesidad de seleccionar)

---

## 💡 LEDs INDICADORES

### **LEDs de Botones (D9-D12):**
Muestran qué propiedad está activa:

| SET | LED 1 (D9) | LED 2 (D10) | LED 3 (D11) |
|-----|------------|-------------|-------------|
| **A** | HUE | SATURACIÓN | LUMINOSIDAD |
| **B** | TAMAÑO | OPACIDAD | FLUJO |
| **C** | ZOOM (siempre) | - | - |
| **D** | Función 1 | Función 2 | Función 3 |

### **LED General (A1):**
- Feedback visual de eventos
- Parpadeos al presionar botones
- Indicador de actividad

---

## 🔄 FLUJO DE TRABAJO

### Ejemplo 1: Cambiar el HUE del color
```
1. Presionar BTN1 → Activar SET A
2. BTN0 (si es necesario) → Seleccionar HUE (LED1 encendido)
3. Girar encoder → Ajustar HUE
```

### Ejemplo 2: Cambiar tamaño de pincel
```
1. Presionar BTN2 → Activar SET B
2. BTN0 (si es necesario) → Seleccionar TAMAÑO (LED1 encendido)
3. Girar encoder → Ajustar TAMAÑO
```

### Ejemplo 3: Hacer zoom
```
1. Presionar BTN3 → Activar SET C
2. Girar encoder → Zoom in/out inmediato
   O
   BTN0 click simple → Zoom 100%
   O
   BTN0 doble click → Ajustar a pantalla
```

---

## 🆚 COMPARACIÓN CON VERSIÓN ANTERIOR

| Aspecto | v2.x (Anterior) | v3.0 (Nueva) |
|---------|-----------------|--------------|
| **Cambio de SET** | BTN0 (cíclico) | BTN1-4 (directo) |
| **Selección de función** | BTN1-4 | BTN0 (cíclico) |
| **Funciones por SET** | 4 | 3 (más limpio) |
| **LEDs** | Solo general | 4 LEDs individuales + general |
| **Set C** | 4 funciones | Zoom directo + 2 acciones BTN0 |
| **Velocidad** | 2 clicks mínimo | 1 click directo al SET |

---

## ✅ VENTAJAS DE LA NUEVA LÓGICA

1. **Acceso más rápido**: Un solo click para cambiar de SET
2. **Más intuitivo**: BTN1-4 en línea → Sets A-B-C-D
3. **LEDs informativos**: Sabes qué propiedad está activa
4. **Menos clicks**: 3 propiedades por SET (suficientes)
5. **Set C optimizado**: Zoom siempre disponible con encoder
6. **Escalable**: Fácil agregar SET D en el futuro

---

## 🎯 CASOS DE USO

### **Pintar con cambios rápidos de color:**
```
SET A activo → BTN0 para cambiar HUE/SAT/LUM → Encoder ajusta
```

### **Ajustar pincel mientras pintas:**
```
BTN2 (SET B) → BTN0 para TAMAÑO/OPACIDAD/FLUJO → Encoder ajusta
```

### **Navegar por el canvas:**
```
BTN3 (SET C) → Encoder para zoom → BTN0 doble para ajustar pantalla
```

### **Workflow completo:**
```
1. BTN1 (Color) → Ajustar HUE con encoder
2. BTN2 (Pincel) → Ajustar TAMAÑO con encoder
3. Pintar...
4. BTN3 (Zoom) → Acercar con encoder
5. BTN2 → BTN0 → BTN0 (FLUJO) → Ajustar con encoder
6. Continuar pintando...
```

---

## 🔧 CONFIGURACIÓN DE PROPIEDADES

Para modificar o agregar propiedades, edita el diccionario `tool_sets` en `app.py`:

```python
self.tool_sets = {
    0: {  # Set A
        "letter": "A",
        "color": "#ff6b00",
        "name": "COLOR PICKER",
        "properties": [
            {"name": "HUE", "icon": "🎨", "action": self.modify_hue, "led": 1},
            {"name": "SATURACIÓN", "icon": "🌈", "action": self.modify_saturation, "led": 2},
            {"name": "LUMINOSIDAD", "icon": "💡", "action": self.modify_brightness, "led": 3}
        ]
    },
    # ... más sets
}
```

---

## 📊 RESUMEN TÉCNICO

- **4 Sets disponibles** (A, B, C, D)
- **3 propiedades por Set** (excepto C que es especial)
- **5 LEDs** (4 para propiedades + 1 general)
- **Detección de doble click** en BTN0 para Set C
- **Scripts JSX** para control directo de Photoshop
- **Comunicación serial** optimizada con Arduino

---

## 🚀 PRÓXIMAS MEJORAS POSIBLES

1. **SET D personalizable** desde interfaz
2. **Presets guardables** para diferentes workflows
3. **Atajos personalizables** por usuario
4. **Macros** para secuencias de acciones
5. **Integración con otros programas** (Illustrator, Blender, etc.)
