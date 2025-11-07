"""
Encoder Controller - Raspberry Pi Pico (RP2040)
Firmware CircuitPython v1.0

USB HID Keyboard para control de Photoshop
"""

import board
import digitalio
import rotaryio
import usb_hid
import time
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control import ConsumerControl

# ============================================
# CONFIGURACIÓN DE PINES
# ============================================

# Encoder Rotatorio
ENCODER_DT_PIN = board.GP2
ENCODER_CLK_PIN = board.GP3
ENCODER_SW_PIN = board.GP4  # BTN0

# Botones Externos
BTN1_PIN = board.GP5
BTN2_PIN = board.GP6
BTN3_PIN = board.GP7
BTN4_PIN = board.GP8

# LEDs (opcional)
LED_GENERAL_PIN = board.GP9
LED1_PIN = board.GP10
LED2_PIN = board.GP11
LED3_PIN = board.GP12
LED4_PIN = board.GP13

# ============================================
# CONSTANTES
# ============================================

# Tiempos de debounce (segundos)
BUTTON_DEBOUNCE = 0.05  # 50ms
LONG_PRESS_THRESHOLD = 0.5  # 500ms para clic largo

# Sensibilidad del encoder
ENCODER_DIVISOR = 4  # 4 pulsos = 1 detent

# ============================================
# CONFIGURACIÓN DE SETS
# ============================================

# SET 0 (A) - Color Picker
SET_A = {
    "name": "COLOR PICKER",
    "encoder_cw": Keycode.RIGHT_BRACKET,    # ] para incrementar
    "encoder_ccw": Keycode.LEFT_BRACKET,    # [ para decrementar
    "btn0_short": Keycode.SPACE,            # Cambiar propiedad
    "btn0_long": Keycode.X,                 # Intercambiar colores
}

# SET 1 (B) - Propiedades Pincel
SET_B = {
    "name": "BRUSH PROPERTIES",
    "encoder_cw": Keycode.RIGHT_BRACKET,    # ] tamaño más grande
    "encoder_ccw": Keycode.LEFT_BRACKET,    # [ tamaño más pequeño
    "btn0_short": Keycode.SPACE,            # Cambiar propiedad
    "btn0_long": Keycode.B,                 # Activar brush
}

# SET 2 (C) - Zoom Control
SET_C = {
    "name": "ZOOM CONTROL",
    "encoder_cw": (Keycode.CONTROL, Keycode.EQUALS),       # Ctrl + = (Zoom In)
    "encoder_ccw": (Keycode.CONTROL, Keycode.MINUS),       # Ctrl - - (Zoom Out)
    "btn0_short": (Keycode.CONTROL, Keycode.ONE),          # Ctrl + 1 (100%)
    "btn0_long": (Keycode.CONTROL, Keycode.ZERO),          # Ctrl + 0 (Fit)
}

# SET 3 (D) - Disponible
SET_D = {
    "name": "CUSTOM SET",
    "encoder_cw": Keycode.RIGHT_ARROW,
    "encoder_ccw": Keycode.LEFT_ARROW,
    "btn0_short": Keycode.SPACE,
    "btn0_long": Keycode.ENTER,
}

SETS = [SET_A, SET_B, SET_C, SET_D]

# ============================================
# INICIALIZACIÓN DE HARDWARE
# ============================================

# USB HID Keyboard
keyboard = Keyboard(usb_hid.devices)
consumer_control = ConsumerControl(usb_hid.devices)

# Encoder (usando RotaryIO - implementado en hardware)
encoder = rotaryio.IncrementalEncoder(ENCODER_CLK_PIN, ENCODER_DT_PIN, divisor=ENCODER_DIVISOR)

# Botones (con pull-up interno)
btn0 = digitalio.DigitalInOut(ENCODER_SW_PIN)
btn0.direction = digitalio.Direction.INPUT
btn0.pull = digitalio.Pull.UP

btn1 = digitalio.DigitalInOut(BTN1_PIN)
btn1.direction = digitalio.Direction.INPUT
btn1.pull = digitalio.Pull.UP

btn2 = digitalio.DigitalInOut(BTN2_PIN)
btn2.direction = digitalio.Direction.INPUT
btn2.pull = digitalio.Pull.UP

btn3 = digitalio.DigitalInOut(BTN3_PIN)
btn3.direction = digitalio.Direction.INPUT
btn3.pull = digitalio.Pull.UP

btn4 = digitalio.DigitalInOut(BTN4_PIN)
btn4.direction = digitalio.Direction.INPUT
btn4.pull = digitalio.Pull.UP

# LEDs (opcional - comentar si no se usan)
try:
    led_general = digitalio.DigitalInOut(LED_GENERAL_PIN)
    led_general.direction = digitalio.Direction.OUTPUT
    
    led1 = digitalio.DigitalInOut(LED1_PIN)
    led1.direction = digitalio.Direction.OUTPUT
    
    led2 = digitalio.DigitalInOut(LED2_PIN)
    led2.direction = digitalio.Direction.OUTPUT
    
    led3 = digitalio.DigitalInOut(LED3_PIN)
    led3.direction = digitalio.Direction.OUTPUT
    
    led4 = digitalio.DigitalInOut(LED4_PIN)
    led4.direction = digitalio.Direction.OUTPUT
    
    LEDS_ENABLED = True
    print("[INIT] LEDs habilitados")
except:
    LEDS_ENABLED = False
    print("[INIT] LEDs deshabilitados")

# ============================================
# VARIABLES DE ESTADO
# ============================================

current_set = 0  # SET activo (0-3)
last_encoder_position = encoder.position

# Estado de botones (para debounce)
buttons = [btn1, btn2, btn3, btn4]
button_states = [True, True, True, True]  # True = no presionado (pull-up)
button_last_time = [0, 0, 0, 0]

# Estado de BTN0 (para clic largo)
btn0_state = True
btn0_press_time = 0

# ============================================
# FUNCIONES AUXILIARES
# ============================================

def send_key(key):
    """Enviar una tecla o combinación de teclas"""
    if isinstance(key, tuple):
        # Combinación (ej: Ctrl+C)
        for k in key:
            keyboard.press(k)
        time.sleep(0.01)
        for k in key:
            keyboard.release(k)
    else:
        # Tecla simple
        keyboard.press(key)
        time.sleep(0.01)
        keyboard.release(key)
    
    # Feedback LED (si está habilitado)
    if LEDS_ENABLED:
        led_general.value = True
        time.sleep(0.05)
        led_general.value = False

def update_leds():
    """Actualizar LEDs según el SET activo"""
    if not LEDS_ENABLED:
        return
    
    led1.value = (current_set == 0)
    led2.value = (current_set == 1)
    led3.value = (current_set == 2)
    led4.value = (current_set == 3)

def handle_encoder():
    """Procesar movimiento del encoder"""
    global last_encoder_position
    
    current_position = encoder.position
    
    if current_position != last_encoder_position:
        direction = 1 if current_position > last_encoder_position else -1
        last_encoder_position = current_position
        
        # Obtener SET activo
        active_set = SETS[current_set]
        
        # Enviar tecla según dirección
        if direction > 0:
            send_key(active_set["encoder_cw"])
            print(f"[ENCODER] CW - {active_set['name']}")
        else:
            send_key(active_set["encoder_ccw"])
            print(f"[ENCODER] CCW - {active_set['name']}")

def handle_btn0():
    """Procesar BTN0 (switch del encoder) con clic corto/largo"""
    global btn0_state, btn0_press_time
    
    current_state = btn0.value
    
    # Detectar presión
    if not current_state and btn0_state:  # Botón presionado (LOW)
        btn0_press_time = time.monotonic()
        btn0_state = False
    
    # Detectar liberación
    elif current_state and not btn0_state:  # Botón liberado (HIGH)
        press_duration = time.monotonic() - btn0_press_time
        btn0_state = True
        
        active_set = SETS[current_set]
        
        # Determinar clic corto o largo
        if press_duration >= LONG_PRESS_THRESHOLD:
            # Clic largo
            send_key(active_set["btn0_long"])
            print(f"[BTN0] LONG - {active_set['name']}")
        else:
            # Clic corto
            send_key(active_set["btn0_short"])
            print(f"[BTN0] SHORT - {active_set['name']}")

def handle_buttons():
    """Procesar BTN1-4 (cambio de SET)"""
    global current_set, button_states, button_last_time
    
    current_time = time.monotonic()
    
    for i, button in enumerate(buttons):
        current_state = button.value
        
        # Detectar cambio con debounce
        if current_state != button_states[i]:
            if (current_time - button_last_time[i]) > BUTTON_DEBOUNCE:
                button_states[i] = current_state
                button_last_time[i] = current_time
                
                # Presión (LOW = presionado con pull-up)
                if not current_state:
                    current_set = i
                    update_leds()
                    print(f"[BTN{i+1}] SET {chr(65+i)} - {SETS[i]['name']}")

# ============================================
# SECUENCIA DE INICIO
# ============================================

print("\n" + "="*50)
print("  Encoder Controller - Pi Pico (RP2040)")
print("  CircuitPython Edition v1.0")
print("="*50)
print(f"[INIT] USB HID habilitado")
print(f"[INIT] Encoder configurado (GP2, GP3)")
print(f"[INIT] Botones: BTN0-4 (GP4-8)")
print(f"[INIT] SET activo: {SETS[current_set]['name']}")
print("="*50 + "\n")

# Parpadeo de LEDs al inicio
if LEDS_ENABLED:
    for _ in range(3):
        led_general.value = True
        time.sleep(0.1)
        led_general.value = False
        time.sleep(0.1)
    
    update_leds()

print("[READY] Esperando input...\n")

# ============================================
# LOOP PRINCIPAL
# ============================================

while True:
    try:
        # Procesar encoder
        handle_encoder()
        
        # Procesar BTN0 (switch encoder)
        handle_btn0()
        
        # Procesar BTN1-4 (cambio de SET)
        handle_buttons()
        
        # Pequeña pausa para no saturar la CPU
        time.sleep(0.001)  # 1ms
        
    except Exception as e:
        print(f"[ERROR] {e}")
        time.sleep(1)
