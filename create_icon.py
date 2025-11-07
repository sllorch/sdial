# Script para crear icono desde una imagen
# Requiere Pillow: pip install Pillow

from PIL import Image, ImageDraw, ImageFont

# Crear imagen 256x256
img = Image.new('RGB', (256, 256), color='#2b2b2b')
draw = ImageDraw.Draw(img)

# Dibujar un círculo de fondo
draw.ellipse([20, 20, 236, 236], fill='#0078d7', outline='#ffffff', width=8)

# Dibujar símbolo de encoder
draw.arc([60, 60, 196, 196], 0, 270, fill='#ffffff', width=15)
draw.ellipse([116, 116, 140, 140], fill='#ffffff')

# Guardar como ICO
sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
img.save('icon.ico', format='ICO', sizes=sizes)
print("✅ Icono creado: icon.ico")
