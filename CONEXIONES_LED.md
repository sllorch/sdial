# 🔌 Diagrama de Conexiones - Arduino Nano con LEDs

## 📋 Componentes necesarios:

- 1x Arduino Nano
- 1x Encoder rotativo con switch integrado
- 4x Pulsadores (botones)
- 5x LEDs (1 general + 4 para botones)
- 5x Resistencias 220Ω-330Ω (para los LEDs)
- Cables de conexión
- Protoboard

---

## 🔗 CONEXIONES COMPLETAS:

### 🎛️ **ENCODER ROTATIVO:**
```
Encoder Pin    →    Arduino Pin
─────────────────────────────────
CLK (A)        →    D3
DT  (B)        →    D2
SW  (Switch)   →    D4
GND            →    GND
VCC/+          →    5V
```

### 🔘 **PULSADORES (BTN1-4):**
```
Botón          →    Arduino Pin
─────────────────────────────────
BTN1           →    D5
BTN2           →    D6
BTN3           →    D7
BTN4           →    D8

Nota: Todos los botones conectados con pull-up interno
      (Un lado del botón al pin, otro lado a GND)
```

### 💡 **LEDs INDIVIDUALES (Nuevos):**
```
LED            →    Arduino Pin    →    Conexión
───────────────────────────────────────────────────
LED_BTN1       →    D9             →    [Pin D9] → [Resistencia 220Ω] → [LED+] → [LED-] → [GND]
LED_BTN2       →    D10            →    [Pin D10] → [Resistencia 220Ω] → [LED+] → [LED-] → [GND]
LED_BTN3       →    D11            →    [Pin D11] → [Resistencia 220Ω] → [LED+] → [LED-] → [GND]
LED_BTN4       →    D12            →    [Pin D12] → [Resistencia 220Ω] → [LED+] → [LED-] → [GND]
```

### 💡 **LED GENERAL (Indicador de estado):**
```
LED General    →    Arduino Pin    →    Conexión
───────────────────────────────────────────────────
LED_GENERAL    →    A1             →    [Pin A1] → [Resistencia 220Ω] → [LED+] → [LED-] → [GND]
```

---

## 📊 RESUMEN DE PINES USADOS:

### Pines Digitales:
```
D2  = Encoder DT (B)
D3  = Encoder CLK (A)
D4  = Encoder Switch (BTN0)
D5  = Pulsador BTN1
D6  = Pulsador BTN2
D7  = Pulsador BTN3
D8  = Pulsador BTN4
D9  = LED BTN1  ← NUEVO
D10 = LED BTN2  ← NUEVO
D11 = LED BTN3  ← NUEVO
D12 = LED BTN4  ← NUEVO
```

### Pines Analógicos (usados como digitales):
```
A1  = LED General (indicador)
```

### Alimentación:
```
5V  = Alimentación positiva
GND = Tierra común (conectar todos los GND)
```

---

## 🎨 DIAGRAMA VISUAL:

```
                    ┌─────────────────────┐
                    │   ARDUINO NANO      │
                    │                     │
         ┌──────────┤ D2  (Encoder DT)    │
         │  ┌───────┤ D3  (Encoder CLK)   │
         │  │  ┌────┤ D4  (Encoder SW)    │
         │  │  │    │                     │
         │  │  │ ┌──┤ D5  (BTN1)          │
         │  │  │ │┌─┤ D6  (BTN2)          │
         │  │  │ ││┌┤ D7  (BTN3)          │
         │  │  │ │││├┤ D8  (BTN4)          │
         │  │  │ ││││                     │
         │  │  │ ││││ ┌──────┤ D9  (LED BTN1) ───→ [R] → LED1 → GND
         │  │  │ ││││ │ ┌────┤ D10 (LED BTN2) ───→ [R] → LED2 → GND
         │  │  │ ││││ │ │ ┌──┤ D11 (LED BTN3) ───→ [R] → LED3 → GND
         │  │  │ ││││ │ │ │┌─┤ D12 (LED BTN4) ───→ [R] → LED4 → GND
         │  │  │ ││││ │ │ ││ │                     │
         │  │  │ ││││ │ │ ││ └──────┤ A1  (LED General) ─→ [R] → LED0 → GND
         │  │  │ ││││ │ │ ││        │                     │
    [ENCODER]  │ ││││ │ │ ││        │ 5V  ←─── VCC       │
         │  │  │ ││││ │ │ ││        │ GND ←─── GND       │
         └──┴──┘ ││││ │ │ ││        └─────────────────────┘
                 ││││ │ │ ││
              [BTN1] │ │ ││
                [BTN2] │ ││
                  [BTN3] ││
                    [BTN4]│
```

---

## ⚡ FUNCIONAMIENTO DE LOS LEDS:

### 🔵 **LEDs de Botones (D9-D12):**
- Se **encienden** cuando la función correspondiente está **ACTIVA**
- Solo **UN LED** estará encendido a la vez en cada SET
- Python controla cuál LED debe estar encendido según la función seleccionada

### Ejemplo:
```
SET A - Color Picker:
  BTN1 presionado → LED1 ON  (función HUE activa)
  BTN2 presionado → LED1 OFF, LED2 ON (función SATURACIÓN activa)
```

### 🟢 **LED General (A1):**
- Feedback visual de eventos (parpadeos)
- Indicador de estado general del sistema
- No afecta los LEDs de funciones

---

## 🔧 COMANDOS NUEVOS DESDE PYTHON:

### Encender/Apagar LED individual:
```python
# Encender LED del botón 1
arduino.write(b'LED_BTN:1:ON\n')

# Apagar LED del botón 2
arduino.write(b'LED_BTN:2:OFF\n')

# Apagar todos los LEDs de botones
arduino.write(b'LED_BTN:ALL_OFF\n')
```

### Consultar estado:
```python
# Ver estado de todos los LEDs
arduino.write(b'STATUS\n')
# Respuesta: LED:OFF
#            LED_BTN:1010  (LED1 ON, LED2 OFF, LED3 ON, LED4 OFF)
```

---

## 🎯 SECUENCIA DE INICIO:

Al encender el Arduino, verás:
1. LEDs 1→2→3→4 se encienden secuencialmente (100ms cada uno)
2. Pausa de 200ms
3. LEDs 1→2→3→4 se apagan secuencialmente (100ms cada uno)
4. LED general parpadea 2 veces
5. Sistema listo para usar

---

## 📝 NOTAS IMPORTANTES:

1. **Resistencias**: Usa 220Ω-330Ω para cada LED (5 resistencias en total)
2. **Polaridad LED**: Ánodo (+, pata larga) hacia resistencia, Cátodo (-, pata corta) a GND
3. **GND común**: Todos los GND deben estar conectados juntos
4. **Pines libres**: D0, D1, A0, A2-A7 disponibles para expansión futura
5. **Corriente**: Cada LED consume ~15-20mA con resistencia de 220Ω

---

## ✅ CHECKLIST DE INSTALACIÓN:

- [ ] Encoder conectado a D2, D3, D4
- [ ] 4 pulsadores conectados a D5, D6, D7, D8
- [ ] 5 LEDs con sus resistencias instalados
- [ ] LED1 conectado a D9
- [ ] LED2 conectado a D10
- [ ] LED3 conectado a D11
- [ ] LED4 conectado a D12
- [ ] LED General conectado a A1
- [ ] Todos los GND conectados
- [ ] Alimentación 5V conectada
- [ ] Código actualizado cargado en Arduino
- [ ] Secuencia de inicio funciona correctamente
