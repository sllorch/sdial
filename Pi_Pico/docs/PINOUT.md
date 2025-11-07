# 📌 PINOUT - Raspberry Pi Pico Encoder Controller

## 🎯 Esquema de Conexiones

```
┌─────────────────────────────────────────┐
│     Raspberry Pi Pico (RP2040)          │
│                                         │
│   [USB]                                 │
│     │                                   │
│   ┌─┴─────────────────────────────┐   │
│   │                                 │   │
│   │  GP0                       VBUS │   │ → 5V (No usar para encoder)
│   │  GP1                       VSYS │   │ → 5V
│   │  GP2  ────────► ENCODER_DT  GND │   │ → GND común
│   │  GP3  ────────► ENCODER_CLK 3V3 │   │ → 3.3V (usar para encoder)
│   │  GP4  ────────► BTN0 (SW)   ... │   │
│   │  GP5  ────────► BTN1            │   │
│   │  GP6  ────────► BTN2            │   │
│   │  GP7  ────────► BTN3            │   │
│   │  GP8  ────────► BTN4            │   │
│   │  GP9  ────────► LED_GENERAL     │   │
│   │  GP10 ────────► LED1            │   │
│   │  GP11 ────────► LED2            │   │
│   │  GP12 ────────► LED3            │   │
│   │  GP13 ────────► LED4            │   │
│   │  ...                            │   │
│   └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

---

## 🔌 Tabla de Conexiones

### Encoder Rotatorio (KY-040)

| Pin Encoder | Pin Pico | Descripción | Notas |
|-------------|----------|-------------|-------|
| **CLK** (A) | **GP3** | Canal A del encoder | Lectura principal |
| **DT** (B) | **GP2** | Canal B del encoder | Detección de dirección |
| **SW** | **GP4** | Switch integrado (BTN0) | Botón al presionar encoder |
| **VCC** | **3.3V** | Alimentación | ⚠️ **NO conectar a 5V** |
| **GND** | **GND** | Tierra | Común con Pico |

**⚠️ IMPORTANTE:**
- Usa **3.3V**, NO 5V
- El encoder KY-040 funciona con 3.3V
- Si tu encoder requiere 5V, usa un level shifter

---

### Botones Externos (BTN1-4)

| Botón | Pin Pico | Pull-up | Conexión |
|-------|----------|---------|----------|
| **BTN1** | **GP5** | Interno | Un lado a GP5, otro a GND |
| **BTN2** | **GP6** | Interno | Un lado a GP6, otro a GND |
| **BTN3** | **GP7** | Interno | Un lado a GP7, otro a GND |
| **BTN4** | **GP8** | Interno | Un lado a GP8, otro a GND |

**📌 Notas:**
- No necesitan resistencias pull-up externas
- Presionar el botón conecta el pin a GND
- Estado normal: HIGH (3.3V)
- Estado presionado: LOW (0V)

---

### LEDs Indicadores (Opcional)

| LED | Pin Pico | Resistencia | Conexión |
|-----|----------|-------------|----------|
| **LED General** | **GP9** | 220Ω | GP9 → Resistencia → LED (ánodo) → GND (cátodo) |
| **LED1** (SET A) | **GP10** | 220Ω | GP10 → Resistencia → LED → GND |
| **LED2** (SET B) | **GP11** | 220Ω | GP11 → Resistencia → LED → GND |
| **LED3** (SET C) | **GP12** | 220Ω | GP12 → Resistencia → LED → GND |
| **LED4** (SET D) | **GP13** | 220Ω | GP13 → Resistencia → LED → GND |

**📌 Notas:**
- Resistencias de 220Ω recomendadas (150Ω - 330Ω OK)
- LEDs estándar de 5mm
- Polaridad: ánodo (+) hacia el pin, cátodo (-) a GND

---

## 🎨 Diagrama Pictórico

### Encoder Rotatorio
```
     ┌──────────────┐
     │   KY-040     │
     │   ENCODER    │
     │              │
     │  CLK  ───────┼───► GP3
     │  DT   ───────┼───► GP2
     │  SW   ───────┼───► GP4
     │  +    ───────┼───► 3.3V
     │  GND  ───────┼───► GND
     │              │
     └──────────────┘
```

### Botones
```
   BTN1          BTN2          BTN3          BTN4
     │             │             │             │
     ├─────GP5     ├─────GP6     ├─────GP7     ├─────GP8
     │             │             │             │
     └─────GND     └─────GND     └─────GND     └─────GND
```

### LEDs
```
   GP9 ─── 220Ω ─── LED (General) ─── GND
   GP10 ── 220Ω ─── LED1 (SET A)  ─── GND
   GP11 ── 220Ω ─── LED2 (SET B)  ─── GND
   GP12 ── 220Ω ─── LED3 (SET C)  ─── GND
   GP13 ── 220Ω ─── LED4 (SET D)  ─── GND
```

---

## 🔧 Montaje en Protoboard

### Layout Sugerido
```
                    Pi Pico
                  ┌─────────┐
   3.3V  ────────►│ 3V3     │
   GND   ────────►│ GND     │
                  │         │
   Encoder CLK ──►│ GP3     │
   Encoder DT  ──►│ GP2     │
   Encoder SW  ──►│ GP4     │
                  │         │
   BTN1  ────────►│ GP5     │
   BTN2  ────────►│ GP6     │
   BTN3  ────────►│ GP7     │
   BTN4  ────────►│ GP8     │
                  │         │
   LED General ──►│ GP9     │
   LED1  ────────►│ GP10    │
   LED2  ────────►│ GP11    │
   LED3  ────────►│ GP12    │
   LED4  ────────►│ GP13    │
                  │         │
                  └─────────┘
```

### Paso a Paso
1. **Coloca el Pico** en el centro del protoboard
2. **Conecta alimentación**:
   - Rail positivo → 3.3V del Pico
   - Rail negativo → GND del Pico
3. **Conecta el encoder**:
   - VCC encoder → Rail 3.3V
   - GND encoder → Rail GND
   - CLK → GP3
   - DT → GP2
   - SW → GP4
4. **Conecta botones** (BTN1-4):
   - Un lado de cada botón → GP5, GP6, GP7, GP8
   - Otro lado → Rail GND
5. **Conecta LEDs** (opcional):
   - Cada LED con su resistencia 220Ω
   - Del pin GPx → Resistencia → LED (+) → GND (-)

---

## ⚡ Especificaciones Eléctricas

### Corrientes
| Componente | Corriente | Total |
|------------|-----------|-------|
| Pi Pico (idle) | ~25mA | - |
| Pi Pico (CPU 100%) | ~30mA | - |
| Encoder | 2-5mA | - |
| Botones | 0mA (pull-up) | - |
| LED × 5 | ~20mA cada uno | 100mA |
| **TOTAL** | - | **~155mA** |

**Fuente de alimentación:**
- USB proporciona hasta 500mA
- Sobra margen para agregar más componentes

### Voltajes
- **Pico I/O**: 3.3V lógica
- **Encoder**: 3.3V alimentación
- **LEDs**: Forward voltage ~2V (con resistencia)

---

## 🛡️ Protecciones Recomendadas

### Para el Encoder
```
         ┌────────┐
   3.3V ─┤ 100nF  ├─ GND    (Capacitor de desacople)
         └────────┘
```

### Para los Botones
No necesario (debounce por software)

### Para los LEDs
Resistencias de 220Ω ya limitan la corriente

---

## 🎨 Sugerencias de Layout

### Opción 1: Montaje Compacto
- Todo en una protoboard de 400 puntos
- Componentes agrupados por función
- Cables cortos para minimizar ruido

### Opción 2: Caja de Proyecto
- Pico dentro de caja
- Encoder montado en tapa
- Botones en panel frontal
- LEDs visibles desde exterior

### Opción 3: PCB Personalizado
- Diseño en KiCad/Eagle
- Todo integrado en una placa
- Conectores JST para componentes externos

---

## 📸 Fotos de Referencia

Ver carpeta `images/` para:
- `breadboard_layout.jpg` - Layout en protoboard
- `encoder_wiring.jpg` - Conexión detallada del encoder
- `button_wiring.jpg` - Conexión de botones
- `led_wiring.jpg` - Conexión de LEDs

*(Fotos por agregar)*

---

## 🔍 Verificación de Conexiones

### Checklist Antes de Conectar USB

#### Alimentación
- [ ] 3.3V del Pico conectado al rail positivo
- [ ] GND del Pico conectado al rail negativo
- [ ] Encoder alimentado con 3.3V (NO 5V)
- [ ] No hay cortocircuitos entre 3.3V y GND

#### Encoder
- [ ] CLK → GP3
- [ ] DT → GP2
- [ ] SW → GP4
- [ ] VCC → 3.3V
- [ ] GND → GND

#### Botones
- [ ] BTN1 → GP5 y GND
- [ ] BTN2 → GP6 y GND
- [ ] BTN3 → GP7 y GND
- [ ] BTN4 → GP8 y GND

#### LEDs (opcional)
- [ ] Cada LED con resistencia 220Ω
- [ ] Polaridad correcta (ánodo al pin)
- [ ] Cátodos a GND

---

## 🐛 Problemas Comunes

### Encoder no funciona
**Posibles causas:**
- CLK y DT invertidos → Intercambiar GP2 y GP3
- Alimentación incorrecta → Verificar 3.3V
- Cables flojos → Revisar conexiones

### Botones no responden
**Posibles causas:**
- No están conectados a GND
- Botón defectuoso → Probar con otro
- Pin incorrecto → Verificar GP5-8

### LEDs no encienden
**Posibles causas:**
- Polaridad invertida → Girar LED 180°
- Sin resistencia → Agregar 220Ω
- Pin incorrecto → Verificar GP9-13

---

## 📚 Referencias

### Datasheets
- **Pi Pico Pinout**: https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf
- **RP2040**: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
- **KY-040 Encoder**: https://components101.com/sensors/ky-040-rotary-encoder-pinout-datasheet

### Herramientas
- **Pinout.xyz**: https://pico.pinout.xyz/
- **Fritzing**: Software para diagramas de protoboard
- **KiCad**: Diseño de PCB

---

## 🎓 Consejos Avanzados

### Usar PIO para Encoder
El RP2040 tiene PIO (Programmable I/O) que puede leer el encoder por hardware:
- Latencia <1µs
- Sin necesidad de polling
- Libera la CPU

### Dual Core
Puedes usar el segundo core del RP2040:
- Core 0: Encoder y botones
- Core 1: LEDs y comunicación

### DMA para LEDs
Si usas muchos LEDs (NeoPixels):
- DMA maneja la señal
- Sin bloquear la CPU

---

**Encoder Controller - Pi Pico Edition**  
Documentación de Pinout v1.0  
Fecha: 06/11/2025
