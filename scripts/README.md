# Scripts JSX para Control de Color en Photoshop

## 📋 Descripción

Estos scripts permiten controlar directamente las propiedades HSB (Hue, Saturation, Brightness) del color foreground y la opacidad de capa en Photoshop **sin necesidad de tener abierto el Color Picker**.

## ✨ NUEVA IMPLEMENTACIÓN - Comunicación COM

Los scripts ahora se ejecutan usando **pywin32** (Windows COM), lo que permite:
- ✅ Comunicación directa con Photoshop en tiempo real
- ✅ Sin abrir ventanas adicionales
- ✅ Ejecución instantánea
- ✅ No requiere buscar el ejecutable de Photoshop

## 📁 Archivos:

### 1. **changeHue.jsx**
- Modifica el matiz (HUE) del color foreground
- Rango: 0-360 grados (wrap-around)
- Incremento: 10° por giro del encoder

### 2. **changeSaturation.jsx**
- Modifica la saturación del color foreground
- Rango: 0-100%
- Incremento: 5% por giro del encoder

### 3. **changeBrightness.jsx**
- Modifica el brillo del color foreground
- Rango: 0-100%
- Incremento: 5% por giro del encoder

### 4. **changeOpacity.jsx**
- Modifica la opacidad de la capa activa
- Rango: 0-100%
- Incremento: 5% por giro del encoder

### 5. **testColor.jsx**
- Script de prueba que muestra los valores HSB actuales

## 🔧 Cómo Funciona

### Método COM (Actual):
```python
import win32com.client
ps = win32com.client.Dispatch("Photoshop.Application")
ps.DoJavaScript(script_content)  # Ejecuta el script directamente
```

1. Python se conecta a Photoshop mediante COM
2. Envía el código JavaScript directamente
3. Photoshop lo ejecuta inmediatamente
4. Los cambios se aplican sin abrir ventanas

### Flujo de ejecución:
1. **Encoder gira** → Python detecta dirección (+1 o -1)
2. **Python calcula incremento** (ej: +10 para HUE)
3. **Lee el script JSX** y reemplaza `var increment = 5;` con el valor calculado
4. **Envía el script a Photoshop** vía COM
5. **Photoshop ejecuta** el script en milisegundos
6. **Color se actualiza** instantáneamente

## ⚙️ Requisitos

### Software necesario:
- ✅ **Adobe Photoshop** (cualquier versión moderna)
- ✅ **Python 3.x**
- ✅ **pywin32** (`pip install pywin32`)

### Configuración de Photoshop:
**IMPORTANTE**: Photoshop debe estar configurado para permitir scripts externos:

1. Abre Photoshop
2. Ve a: **Edit → Preferences → General** (o Ctrl+K)
3. En algunas versiones: **Edit → Preferences → Plug-ins**
4. Busca y habilita: **"Enable Remote Connections"** o **"Enable Scripts from Network"**

## 🧪 Prueba de Conexión

Ejecuta el script de prueba para verificar que todo funciona:

```bash
python test_photoshop_com.py
```

Deberías ver:
```
✅ Conexión exitosa!
✅ Script ejecutado correctamente!
```

## 🎮 Uso en el Encoder Controller

### SET A - Color Picker:
- **BTN1 → Propiedad 1**: HUE (10° por giro)
- **BTN2 → Propiedad 2**: SATURACIÓN (5% por giro)
- **BTN3 → Propiedad 3**: LUMINOSIDAD (5% por giro)
- **BTN0**: Cambia entre propiedades
- **Encoder**: Ajusta la propiedad activa

## 🎨 Ventajas del Método COM

| Característica | Método Anterior | Método COM (Actual) |
|----------------|-----------------|---------------------|
| Velocidad | ❌ Lento | ✅ Instantáneo |
| Ventanas emergentes | ❌ Sí | ✅ No |
| Requiere ruta de PS | ❌ Sí | ✅ No |
| Compatibilidad | ⚠️ Limitada | ✅ Universal |
| Control en tiempo real | ❌ No | ✅ Sí |

## 🐛 Solución de Problemas

### Error: "Invalid class string"
**Causa**: Photoshop no está registrado en COM o no está abierto
**Solución**: 
1. Abre Photoshop
2. Reinicia el encoder controller

### Los scripts no hacen nada
**Causa**: Scripts externos deshabilitados
**Solución**:
1. Edit → Preferences → General
2. Habilita "Enable Remote Connections"
3. Reinicia Photoshop

### Error: "No module named 'win32com'"
**Causa**: pywin32 no instalado
**Solución**: 
```bash
pip install pywin32
```

## 📝 Notas Técnicas

- Los scripts verifican si hay un documento abierto antes de ejecutarse
- Los errores se manejan silenciosamente para no interrumpir el flujo
- El valor de `increment` se reemplaza dinámicamente en cada ejecución
- Los cambios respetan el historial de deshacer de Photoshop

