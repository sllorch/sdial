# 🎮 SISTEMA DE CONFIGURACIÓN PERSONALIZABLE

## 📋 Descripción

El **Encoder Controller v2.1** ahora incluye un sistema de configuración completamente personalizable que permite al usuario definir sus propias herramientas y propiedades para cada SET, sin necesidad de modificar código.

---

## 🎯 Características Principales

### ✨ Editor Gráfico Intuitivo
- Interfaz visual para personalizar cada SET (A, B, C, D)
- Cambio de colores, nombres e iconos
- Gestión de propiedades por SET
- Vista previa en tiempo real

### 🔧 Configuración Flexible
- **4 SETs personalizables** (A, B, C, D)
- **Propiedades ilimitadas** por SET
- **Incrementos ajustables** para cada propiedad
- **Acciones especiales** para BTN0 (clic corto/largo)

### 💾 Gestión de Configuración
- Guardar configuraciones personalizadas
- Backup automático antes de guardar
- Restaurar configuración predeterminada
- Formato JSON fácil de editar manualmente

---

## 📂 Archivos del Sistema

```
encoder controller/
├── app.py                    # Aplicación principal
├── config.json              # Configuración personalizada
├── config_editor.py         # Editor de configuración (GUI)
└── CONFIGURACION.md         # Este documento
```

---

## 🚀 Cómo Usar el Editor

### 1️⃣ Abrir el Editor

Desde la aplicación principal:
1. Ejecuta `app.py`
2. Haz clic en el botón **"⚙️ Editor"** (parte superior derecha)

O directamente:
```bash
python config_editor.py
```

### 2️⃣ Seleccionar un SET

Haz clic en uno de los 4 botones de SET en la parte superior:
- **SET A** - Color Picker (naranja)
- **SET B** - Propiedades Pincel (verde)
- **SET C** - Zoom Control (azul)
- **SET D** - Disponible (rosa)

### 3️⃣ Editar Configuración del SET

**Panel Izquierdo - Configuración del SET:**
- **Nombre del SET**: Cambia el nombre descriptivo
- **Color del SET**: Haz clic en "Cambiar Color" para elegir un color
- **Lista de Propiedades**: Muestra todas las propiedades del SET

**Botones de Gestión:**
- ➕ **Agregar**: Añade una nueva propiedad
- 🗑️ **Eliminar**: Elimina la propiedad seleccionada
- ⬆️ **Subir**: Mueve la propiedad hacia arriba
- ⬇️ **Bajar**: Mueve la propiedad hacia abajo

### 4️⃣ Editar una Propiedad

**Panel Derecho - Editar Propiedad:**
1. Selecciona una propiedad de la lista
2. Modifica los campos:
   - **Nombre**: Nombre descriptivo (ej: "HUE", "TAMAÑO")
   - **Icono**: Emoji o símbolo (ej: 🎨, 🔧, 💡)
   - **Acción**: Función a ejecutar (ver lista de acciones disponibles)
   - **Incremento**: Valor de cambio por paso del encoder

3. Haz clic en **"✅ APLICAR CAMBIOS"**

### 5️⃣ Guardar Configuración

Haz clic en **"💾 GUARDAR CONFIGURACIÓN"** (parte inferior)
- Se crea un backup automático: `config_backup_YYYYMMDD_HHMMSS.json`
- La aplicación principal cargará la nueva configuración al reiniciar

---

## 🎛️ Acciones Disponibles

### 🎨 COLOR
| Acción | Descripción | Incremento Sugerido |
|--------|-------------|---------------------|
| `modify_hue` | Modificar Matiz (0-360°) | 10 |
| `modify_saturation` | Modificar Saturación (0-100%) | 5 |
| `modify_brightness` | Modificar Luminosidad (0-100%) | 5 |

### 🖌️ BRUSH (Pincel)
| Acción | Descripción | Incremento Sugerido |
|--------|-------------|---------------------|
| `modify_brush_size` | Tamaño de Pincel ([ ]) | 1 |
| `modify_brush_opacity` | Opacidad de Pincel (0-9) | 10 |
| `modify_brush_flow` | Flujo de Pincel (Shift+0-9) | 10 |
| `modify_brush_hardness` | Dureza de Pincel ({ }) | 1 |

### 🔧 TOOLS (Herramientas)
| Acción | Descripción | Incremento |
|--------|-------------|-----------|
| `activate_brush_tool` | Activar Herramienta Pincel (B) | 1 |
| `activate_eraser_tool` | Activar Herramienta Borrador (E) | 1 |

### 🔍 ZOOM
| Acción | Descripción | Incremento Sugerido |
|--------|-------------|---------------------|
| `modify_zoom` | Zoom In/Out (Ctrl +/-) | 5 |
| `zoom_100_percent` | Zoom 100% (Ctrl+1) | - |
| `zoom_fit_screen` | Ajustar a Pantalla (Ctrl+0) | - |

### 📐 LAYER (Capas)
| Acción | Descripción | Incremento Sugerido |
|--------|-------------|---------------------|
| `modify_color_opacity` | Opacidad de Capa (0-100%) | 5 |

### ⚙️ Sin Acción
Selecciona **"null (Sin acción)"** para propiedades sin función asignada.

---

## 🎯 Ejemplos de Configuración

### Ejemplo 1: SET de Ajustes Rápidos
```json
{
  "letter": "D",
  "color": "#ff9900",
  "name": "AJUSTES RÁPIDOS",
  "properties": [
    {
      "name": "ZOOM",
      "icon": "🔍",
      "action": "modify_zoom",
      "increment": 10
    },
    {
      "name": "OPACIDAD CAPA",
      "icon": "👻",
      "action": "modify_color_opacity",
      "increment": 10
    }
  ],
  "btn0_short": "zoom_100_percent",
  "btn0_long": "zoom_fit_screen"
}
```

### Ejemplo 2: SET de Herramientas
```json
{
  "letter": "C",
  "color": "#6699ff",
  "name": "HERRAMIENTAS",
  "properties": [
    {
      "name": "PINCEL",
      "icon": "🖌️",
      "action": "activate_brush_tool",
      "increment": 1
    },
    {
      "name": "BORRADOR",
      "icon": "🧹",
      "action": "activate_eraser_tool",
      "increment": 1
    }
  ]
}
```

---

## 🔄 Comportamiento de BTN0

BTN0 (switch del encoder) tiene **2 funciones**:
- **Clic Corto** (< 500ms): Acción definida en `btn0_short`
- **Clic Largo** (≥ 500ms): Acción definida en `btn0_long`

### Configuración en JSON:
```json
{
  "btn0_short": "zoom_100_percent",
  "btn0_long": "zoom_fit_screen"
}
```

Si no se define, BTN0 realizará la acción predeterminada (cambio de propiedad).

---

## 📝 Edición Manual de config.json

El archivo `config.json` puede editarse manualmente con cualquier editor de texto.

### Estructura:
```json
{
  "version": "2.1",
  "tool_sets": {
    "0": { /* SET A */ },
    "1": { /* SET B */ },
    "2": { /* SET C */ },
    "3": { /* SET D */ }
  },
  "available_actions": { /* Catálogo de acciones */ },
  "icons": [ /* Lista de iconos disponibles */ ]
}
```

### Validación:
- Usa un validador JSON online: https://jsonlint.com/
- Verifica que todas las comillas sean dobles `"`
- Asegúrate de que las acciones existan en `available_actions`

---

## 🛡️ Backup y Restauración

### Backup Automático
Cada vez que guardas desde el editor, se crea un backup:
```
config_backup_20250106_143022.json
```

### Restaurar Configuración
1. Copia el backup deseado
2. Renómbralo a `config.json`
3. Reinicia la aplicación

### Configuración Predeterminada
Si `config.json` no existe, la aplicación usará la configuración interna predeterminada.

Para restaurar completamente:
1. Elimina o renombra `config.json`
2. Reinicia la aplicación
3. Copia el contenido de `config.json` generado automáticamente

---

## 🎨 Personalización Avanzada

### Agregar Nuevos Iconos
Edita el array `icons` en `config.json`:
```json
"icons": [
  "🎨", "🌈", "💡", "🔧", "👻", "🌊", 
  "🔍", "⚙️", "🖌️", "🧹", "✨", "🌟"
]
```

### Cambiar Colores del SET
Usa códigos hexadecimales:
```json
"color": "#ff6b00"   // Naranja
"color": "#00ff88"   // Verde
"color": "#6666ff"   // Azul
"color": "#ff6699"   // Rosa
```

### Múltiples Propiedades
Puedes agregar tantas propiedades como necesites:
```json
"properties": [
  { /* Propiedad 1 */ },
  { /* Propiedad 2 */ },
  { /* Propiedad 3 */ },
  { /* Propiedad 4 */ },
  { /* ... hasta N */ }
]
```

---

## ⚙️ Configuración del Encoder

### Incrementos Personalizados
El campo `increment` determina cuánto cambia cada vuelta del encoder:

| Función | Incremento Bajo | Incremento Medio | Incremento Alto |
|---------|-----------------|------------------|-----------------|
| Hue | 5° | 10° | 20° |
| Saturación | 2% | 5% | 10% |
| Luminosidad | 2% | 5% | 10% |
| Tamaño Pincel | 1 | 2 | 5 |
| Zoom | 3 | 5 | 10 |

**Recomendación**: Empieza con incrementos medios y ajusta según tu preferencia.

---

## 🐛 Solución de Problemas

### El editor no abre
```bash
# Verificar que existe el archivo
dir config_editor.py

# Ejecutar manualmente
python config_editor.py
```

### La configuración no se carga
1. Verifica que `config.json` existe en el mismo directorio que `app.py`
2. Valida la sintaxis JSON
3. Revisa la consola para mensajes de error

### Las acciones no funcionan
1. Asegúrate de que Photoshop está abierto
2. Verifica que las acciones están correctamente escritas
3. Comprueba que los scripts JSX existen en la carpeta `scripts/`

### Los cambios no se aplican
1. **Reinicia la aplicación** después de guardar la configuración
2. Verifica que guardaste desde el editor (botón verde)
3. Comprueba que no hay errores en la consola

---

## 📖 Flujo de Trabajo Recomendado

### Primera Vez
1. ✅ Ejecuta `app.py` para generar `config.json` predeterminado
2. ✅ Abre el editor con el botón "⚙️ Editor"
3. ✅ Explora la configuración actual
4. ✅ Haz cambios pequeños y prueba

### Personalización
1. 🎯 Identifica qué funciones usas más
2. 🎨 Asigna colores e iconos que sean fáciles de reconocer
3. 🔧 Ajusta incrementos según tu estilo de trabajo
4. 💾 Guarda y prueba

### Mantenimiento
1. 🔄 Crea backups antes de cambios grandes
2. 📝 Documenta configuraciones especiales
3. 🧪 Prueba cada SET después de modificar

---

## 🎓 Consejos Avanzados

### SET Híbrido
Combina múltiples categorías en un solo SET:
```json
{
  "name": "WORKFLOW RÁPIDO",
  "properties": [
    { "name": "ZOOM", "icon": "🔍", "action": "modify_zoom" },
    { "name": "TAMAÑO", "icon": "🔧", "action": "modify_brush_size" },
    { "name": "OPACIDAD", "icon": "👻", "action": "modify_brush_opacity" }
  ]
}
```

### Acciones Directas con BTN0
Usa BTN0 para acciones instantáneas:
```json
{
  "btn0_short": "activate_brush_tool",
  "btn0_long": "activate_eraser_tool"
}
```

### Incrementos Inteligentes
- **Precisión**: Incrementos bajos (1-3)
- **Velocidad**: Incrementos altos (10-20)
- **Balance**: Incrementos medios (5)

---

## 🆘 Soporte y Ayuda

### Documentos Relacionados
- `README.md` - Documentación principal
- `ESTADO_PROYECTO.md` - Estado del proyecto
- `NUEVA_LOGICA.md` - Explicación de la lógica
- `DISTRIBUCION.md` - Guía de distribución

### Problemas Comunes
Ver la sección **🐛 Solución de Problemas** arriba.

### Contacto
Si encuentras errores o tienes sugerencias, documenta:
1. Qué estabas intentando hacer
2. Qué esperabas que pasara
3. Qué pasó en realidad
4. Contenido de `config.json` (si es relevante)

---

## 📊 Configuraciones Predeterminadas

### SET A - COLOR PICKER
```
🎨 HUE (Matiz): ±10°
🌈 SATURACIÓN: ±5%
💡 LUMINOSIDAD: ±5%
```

### SET B - PROPIEDADES PINCEL
```
🔧 TAMAÑO: ±1 paso
👻 OPACIDAD: ±10%
🌊 FLUJO: ±10%
```

### SET C - ZOOM CONTROL
```
🔍 ZOOM IN/OUT: ±5%
BTN0 corto: Zoom 100%
BTN0 largo: Llenar pantalla
```

### SET D - DISPONIBLE
```
⚙️ FUNCIÓN 1: Sin acción
⚙️ FUNCIÓN 2: Sin acción
⚙️ FUNCIÓN 3: Sin acción
```

---

## 🎉 ¡Disfruta la Personalización!

Este sistema está diseñado para adaptarse **a tu flujo de trabajo**, no al revés.

**¡Experimenta, personaliza y encuentra tu configuración perfecta! 🚀**

---

**Encoder Controller v2.1** - Sistema de Configuración Personalizable  
Última actualización: 06/11/2025
