"""
boot.py - Configuración de inicio para Raspberry Pi Pico
Se ejecuta antes que code.py
"""

import storage
import usb_cdc
import usb_hid

# ============================================
# CONFIGURACIÓN USB HID
# ============================================

# Habilitar teclado y consumer control
# (por defecto CircuitPython los tiene habilitados)

print("[BOOT] USB HID configurado como Keyboard")
print("[BOOT] Nombre del dispositivo: Encoder Controller")

# ============================================
# CONFIGURACIÓN DE ALMACENAMIENTO
# ============================================

# Hacer el sistema de archivos de solo lectura desde el host
# Esto permite que el código escriba configuraciones
# Comentar la siguiente línea si quieres editar archivos desde PC
# storage.remount("/", readonly=False)

print("[BOOT] Sistema de archivos: Solo lectura desde host")

# ============================================
# CONFIGURACIÓN SERIAL
# ============================================

# Mantener serial habilitado para debugging
# usb_cdc.disable()  # Descomentar para deshabilitar consola serial

print("[BOOT] Consola serial habilitada para debugging")

# ============================================
# INFORMACIÓN DEL DISPOSITIVO
# ============================================

print("\n" + "="*50)
print("  Encoder Controller - Boot Sequence")
print("  Raspberry Pi Pico (RP2040)")
print("  CircuitPython Firmware")
print("="*50)
print("[BOOT] Configuración completada")
print("[BOOT] Cargando code.py...")
print("="*50 + "\n")
