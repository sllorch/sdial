import serial
import pyautogui
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import os
import sys
import subprocess
import json
from serial.tools import list_ports

class PhotoshopControllerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Encoder Controller v2.1")
        self.root.geometry("600x750")
        self.root.resizable(False, False)
        self.root.configure(bg='#2b2b2b')
        
        self.arduino = None
        self.running = False
        
        # Cargar configuración desde JSON
        self.load_config()
        
        # Estado del controlador - NUEVA LÓGICA
        self.current_tool_set = 0  # Set actual (A=0, B=1, C=2, D=3)
        self.current_property_index = 0  # Índice de la propiedad activa en el set actual (0-2)
        self.btn0_press_time = 0  # Timestamp cuando se presionó BTN0
        self.long_press_threshold = 0.5  # 500ms para considerar clic sostenido
        
        # Variables para Set B - Propiedades del pincel
        self.current_opacity = 100  # Opacidad actual (0-100)
        self.current_flow = 100     # Flujo actual (0-100)
        
        # Colores
        self.bg_color = '#2b2b2b'
        self.fg_color = '#ffffff'
        self.accent_color = '#0078d7'
        self.active_color = '#00ff00'
        
        self.create_widgets()
    
    def load_config(self):
        """Cargar configuración desde config.json"""
        config_file = "config.json"
        
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                # Mapear las acciones desde los nombres en JSON a las funciones reales
                action_map = {
                    "modify_hue": self.modify_hue,
                    "modify_saturation": self.modify_saturation,
                    "modify_brightness": self.modify_brightness,
                    "modify_brush_size": self.modify_brush_size,
                    "modify_brush_opacity": self.modify_brush_opacity,
                    "modify_brush_flow": self.modify_brush_flow,
                    "modify_zoom": self.modify_zoom,
                    "zoom_100_percent": self.zoom_100_percent,
                    "zoom_fit_screen": self.zoom_fit_screen,
                    None: None
                }
                
                # Convertir la configuración JSON a la estructura interna
                self.tool_sets = {}
                for set_id, set_data in config["tool_sets"].items():
                    self.tool_sets[int(set_id)] = {
                        "letter": set_data["letter"],
                        "color": set_data["color"],
                        "name": set_data["name"],
                        "properties": []
                    }
                    
                    # Convertir propiedades
                    for prop in set_data["properties"]:
                        action_name = prop.get("action")
                        self.tool_sets[int(set_id)]["properties"].append({
                            "name": prop["name"],
                            "icon": prop["icon"],
                            "action": action_map.get(action_name),
                            "increment": prop.get("increment", 1)
                        })
                    
                    # Agregar funciones especiales de BTN0 si existen
                    if "btn0_short" in set_data:
                        self.tool_sets[int(set_id)]["btn0_short"] = action_map.get(set_data["btn0_short"])
                    if "btn0_long" in set_data:
                        self.tool_sets[int(set_id)]["btn0_long"] = action_map.get(set_data["btn0_long"])
                
                print("[CONFIG] ✅ Configuración cargada desde config.json")
                
            except Exception as e:
                print(f"[CONFIG] ⚠️ Error al cargar config.json: {e}")
                self.load_default_config()
        else:
            print("[CONFIG] ⚠️ config.json no encontrado, usando configuración predeterminada")
            self.load_default_config()
    
    def load_default_config(self):
        """Cargar configuración predeterminada"""
        self.tool_sets = {
            0: {  # Set A - Color Picker (3 propiedades)
                "letter": "A",
                "color": "#ff6b00",
                "name": "COLOR PICKER",
                "properties": [
                    {"name": "HUE", "icon": "🎨", "action": self.modify_hue, "increment": 10},
                    {"name": "SATURACIÓN", "icon": "🌈", "action": self.modify_saturation, "increment": 5},
                    {"name": "LUMINOSIDAD", "icon": "💡", "action": self.modify_brightness, "increment": 5}
                ]
            },
            1: {  # Set B - Propiedades de Pincel (3 propiedades)
                "letter": "B", 
                "color": "#00ff88",
                "name": "PROPIEDADES PINCEL",
                "properties": [
                    {"name": "TAMAÑO", "icon": "🔧", "action": self.modify_brush_size, "increment": 1},
                    {"name": "OPACIDAD", "icon": "👻", "action": self.modify_brush_opacity, "increment": 10},
                    {"name": "FLUJO", "icon": "🌊", "action": self.modify_brush_flow, "increment": 10}
                ]
            },
            2: {  # Set C - Zoom Control (1 propiedad + acciones BTN0)
                "letter": "C",
                "color": "#6666ff",
                "name": "ZOOM CONTROL",
                "properties": [
                    {"name": "ZOOM IN/OUT", "icon": "🔍", "action": self.modify_zoom, "increment": 5}
                ],
                "btn0_short": self.zoom_100_percent,
                "btn0_long": self.zoom_fit_screen
            },
            3: {  # Set D - Disponible para futuras funciones
                "letter": "D",
                "color": "#ff6699",
                "name": "DISPONIBLE",
                "properties": [
                    {"name": "FUNCIÓN 1", "icon": "⚙️", "action": None, "increment": 1},
                    {"name": "FUNCIÓN 2", "icon": "⚙️", "action": None, "increment": 1},
                    {"name": "FUNCIÓN 3", "icon": "⚙️", "action": None, "increment": 1}
                ]
            }
        }
        
    def create_widgets(self):
        # ========== FRAME SUPERIOR - CONEXIÓN ==========
        connection_frame = tk.Frame(self.root, bg=self.bg_color)
        connection_frame.pack(pady=15, padx=20, fill='x')
        
        tk.Label(connection_frame, text="Puerto COM:", 
                bg=self.bg_color, fg=self.fg_color, 
                font=('Arial', 10)).pack(side='left', padx=5)
        
        self.port_var = tk.StringVar()
        self.port_combo = ttk.Combobox(connection_frame, textvariable=self.port_var, 
                                       width=15, state='readonly')
        self.port_combo.pack(side='left', padx=5)
        
        self.refresh_btn = tk.Button(connection_frame, text="🔄", 
                                     command=self.refresh_ports,
                                     bg=self.accent_color, fg=self.fg_color, 
                                     width=3, font=('Arial', 10))
        self.refresh_btn.pack(side='left', padx=2)
        
        self.connect_btn = tk.Button(connection_frame, text="Conectar", 
                                     command=self.toggle_connection,
                                     bg=self.accent_color, fg=self.fg_color, 
                                     font=('Arial', 10, 'bold'), width=12)
        self.connect_btn.pack(side='left', padx=5)
        
        self.status_label = tk.Label(connection_frame, text="● Desconectado", 
                                     bg=self.bg_color, fg='#ff4444', 
                                     font=('Arial', 10, 'bold'))
        self.status_label.pack(side='left', padx=10)
        
        # Botón de prueba de LEDs
        self.test_led_btn = tk.Button(connection_frame, text="🧪 Test LEDs", 
                                      command=self.test_leds,
                                      bg='#ff9900', fg=self.fg_color, 
                                      font=('Arial', 9), width=10)
        self.test_led_btn.pack(side='left', padx=5)
        
        # Botón para abrir el editor de configuración
        self.config_btn = tk.Button(connection_frame, text="⚙️ Editor", 
                                    command=self.open_config_editor,
                                    bg='#9966ff', fg=self.fg_color, 
                                    font=('Arial', 9), width=10)
        self.config_btn.pack(side='left', padx=5)

        # ========== FRAME - SETS DISPONIBLES (EN LÍNEA) ==========
        sets_frame = tk.Frame(self.root, bg='#3c3c3c', relief='raised', bd=3)
        sets_frame.pack(pady=10, padx=20, fill='x')
        
        tk.Label(sets_frame, text="SETS DISPONIBLES:", 
                bg='#3c3c3c', fg=self.fg_color, 
                font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        # Botones de sets en línea
        self.set_buttons = []
        for i in range(4):
            if i < len(self.tool_sets):
                set_info = self.tool_sets[i]
                btn = tk.Button(sets_frame, 
                              text=f"{set_info['letter']} - {set_info['name']}", 
                              bg='#4a4a4a', fg='#888888',
                              font=('Arial', 10, 'bold'),
                              width=18, height=1,
                              relief='raised', bd=2)
                btn.pack(side='left', padx=5, pady=5)
                self.set_buttons.append(btn)
        
        # ========== FRAME - PROPIEDAD ACTUAL ==========
        property_frame = tk.Frame(self.root, bg='#3c3c3c', relief='raised', bd=3)
        property_frame.pack(pady=10, padx=20, fill='both')
        
        # Icono y nombre de propiedad actual
        property_display = tk.Frame(property_frame, bg='#3c3c3c')
        property_display.pack(pady=10)
        
        self.tool_icon_label = tk.Label(property_display, 
                                        text="❔",
                                        bg='#3c3c3c', fg='#888888', 
                                        font=('Arial', 40))
        self.tool_icon_label.pack(side='left', padx=10)
        
        self.tool_label = tk.Label(property_display, 
                                   text="SELECCIONA UN SET",
                                   bg='#3c3c3c', fg='#888888', 
                                   font=('Arial', 24, 'bold'))
        self.tool_label.pack(side='left', padx=10)
        
        # Separador
        separator = tk.Frame(property_frame, bg='#555555', height=2)
        separator.pack(fill='x', padx=20, pady=5)
        
        # ========== PROPIEDADES DISPONIBLES ==========
        props_header = tk.Frame(property_frame, bg='#3c3c3c')
        props_header.pack(pady=5)
        
        tk.Label(props_header, text="PROPIEDADES DISPONIBLES (BTN0 para cambiar):", 
                bg='#3c3c3c', fg='#aaaaaa', 
                font=('Arial', 10, 'bold')).pack()
        
        # Lista de propiedades
        self.properties_list_frame = tk.Frame(property_frame, bg='#3c3c3c')
        self.properties_list_frame.pack(pady=10, fill='x')
        
        self.property_labels = []  # Lista de labels para las propiedades
        
        # ========== FRAME - LOG ==========
        log_frame = tk.Frame(self.root, bg=self.bg_color)
        log_frame.pack(pady=10, padx=20, fill='both', expand=True)
        
        tk.Label(log_frame, text="REGISTRO DE EVENTOS", 
                bg=self.bg_color, fg=self.fg_color, 
                font=('Arial', 10, 'bold')).pack()
        
        log_container = tk.Frame(log_frame, bg=self.bg_color)
        log_container.pack(fill='both', expand=True)
        
        self.log_text = tk.Text(log_container, height=8, bg='#1e1e1e', 
                               fg='#00ff00', font=('Consolas', 9),
                               wrap='word')
        self.log_text.pack(side='left', fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(log_container, command=self.log_text.yview)
        scrollbar.pack(side='right', fill='y')
        self.log_text.config(yscrollcommand=scrollbar.set)
        
        # Cargar puertos
        self.refresh_ports()
        
        # Inicializar interfaz
        self.update_set_display()
        self.update_property_display()
        
    # ========================================
    # GESTIÓN DE CONEXIÓN
    # ========================================
    
    def refresh_ports(self):
        ports = [port.device for port in list_ports.comports()]
        self.port_combo['values'] = ports
        if ports:
            self.port_combo.current(0)
        self.log("🔄 Puertos COM actualizados")
        
    def toggle_connection(self):
        if not self.running:
            self.connect()
        else:
            self.disconnect()
            
    def connect(self):
        port = self.port_var.get()
        if not port:
            messagebox.showerror("Error", "Selecciona un puerto COM")
            return
            
        try:
            self.arduino = serial.Serial(port, 9600, timeout=1)
            time.sleep(2)  # Esperar inicialización
            self.running = True
            
            self.connect_btn.config(text="Desconectar", bg='#ff4444')
            self.status_label.config(text="● Conectado", fg=self.active_color)
            self.log(f"✓ Conectado a {port}")
            self.log(f"🎯 SET A (COLOR PICKER) activo por defecto")
            self.log(f"ℹ️ BTN1-4: Cambiar SET | BTN0: Click corto/sostenido | Encoder: Ajustar")
            
            # Inicializar interfaz
            self.update_set_display()
            self.update_property_display()
            self.update_leds()
            
            # Iniciar hilo de lectura
            self.read_thread = threading.Thread(target=self.read_arduino, daemon=True)
            self.read_thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar:\n{e}")
            self.log(f"✗ Error: {e}")
            
    def disconnect(self):
        self.running = False
        if self.arduino:
            try:
                self.arduino.close()
            except:
                pass
        
        self.connect_btn.config(text="Conectar", bg=self.accent_color)
        self.status_label.config(text="● Desconectado", fg='#ff4444')
        self.log("⊗ Desconectado")
        
    # ========================================
    # LECTURA Y PROCESAMIENTO ARDUINO
    # ========================================
    
    def read_arduino(self):
        while self.running:
            try:
                if self.arduino.in_waiting > 0:
                    line = self.arduino.readline().decode('utf-8', errors='ignore').strip()
                    if line:
                        self.process_arduino_message(line)
                time.sleep(0.01)
            except Exception as e:
                self.log(f"✗ Error de lectura: {e}")
                break
                
    def process_arduino_message(self, line):
        # Eventos de botones presionados
        if line.startswith("BTN:"):
            btn_num = int(line.split(':')[1])
            self.handle_button_press(btn_num)
        
        # Eventos de botones liberados
        elif line.startswith("BTN_RELEASE:"):
            btn_num = int(line.split(':')[1])
            self.handle_button_release(btn_num)
            
        # Eventos de encoder
        elif line.startswith("ENCODER:"):
            direction = int(line.split(':')[1])
            self.handle_encoder_rotation(direction)
            
        # Mensajes informativos
        elif line.startswith("INFO:"):
            self.log(f"ℹ️ {line[5:]}")
            
        # Errores
        elif line.startswith("ERROR:"):
            self.log(f"✗ {line[6:]}")
            
        # ACK
        elif line.startswith("ACK:"):
            pass  # Ignorar acknowledgements
            
        # Otros
        elif line == "READY":
            self.log("✓ Arduino listo")
        else:
            self.log(f"📩 {line}")
    
    # ========================================
    # MANEJO DE EVENTOS
    # ========================================
    
    def handle_button_press(self, btn_num):
        """
        NUEVA LÓGICA:
        BTN0 = Registrar tiempo de presionado (se procesa en release)
        BTN1-4 = Selección de SET (A, B, C, D)
        """
        
        if btn_num == 0:
            # BTN0 - Registrar timestamp de presionado
            self.btn0_press_time = time.time()
        elif btn_num >= 1 and btn_num <= 4:
            # BTN1-4 - Cambio de SET
            self.change_tool_set(btn_num - 1)  # 0=A, 1=B, 2=C, 3=D
    
    def handle_button_release(self, btn_num):
        """
        Manejo de botón liberado - detecta clic corto vs clic sostenido
        """
        if btn_num == 0:
            # BTN0 - Determinar si fue clic corto o sostenido
            if self.btn0_press_time == 0:
                return
            
            press_duration = time.time() - self.btn0_press_time
            self.btn0_press_time = 0  # Reset
            
            if press_duration >= self.long_press_threshold:
                # CLIC SOSTENIDO (≥500ms)
                self.handle_btn0_long_press()
            else:
                # CLIC CORTO (<500ms)
                self.handle_btn0_short_press()
    
    def handle_btn0_short_press(self):
        """Manejo de clic corto en BTN0"""
        current_set = self.tool_sets[self.current_tool_set]
        
        # Verificar si el SET tiene una acción especial para clic corto
        if "btn0_short" in current_set and current_set["btn0_short"] is not None:
            current_set["btn0_short"]()
        else:
            # Por defecto - Cambio de propiedad
            self.cycle_property()
    
    def handle_btn0_long_press(self):
        """Manejo de clic sostenido en BTN0"""
        current_set = self.tool_sets[self.current_tool_set]
        
        # Verificar si el SET tiene una acción especial para clic sostenido
        if "btn0_long" in current_set and current_set["btn0_long"] is not None:
            self.log("🖱️ Clic sostenido detectado")
            current_set["btn0_long"]()
        else:
            # En otros sets, podría usarse para funciones especiales
            self.log("ℹ️ Clic sostenido (sin función en este set)")
    
    def cycle_property(self):
        """Cambiar a la siguiente propiedad del set actual"""
        current_set = self.tool_sets[self.current_tool_set]
        num_properties = len(current_set["properties"])
        
        if num_properties == 0:
            self.log("⚠️ Este set no tiene propiedades")
            return
        
        # Cambiar a siguiente propiedad
        self.current_property_index = (self.current_property_index + 1) % num_properties
        
        # Obtener la propiedad actual
        current_property = current_set["properties"][self.current_property_index]
        
        # Log
        self.log(f"🔄 Propiedad: {current_property['icon']} {current_property['name']}")
        
        # Actualizar interfaz (sin actualizar LEDs, ya que LEDs muestran el SET, no la propiedad)
        self.update_property_display()
    
    
    def handle_encoder_rotation(self, direction):
        """Encoder ajusta la propiedad activa"""
        current_set = self.tool_sets[self.current_tool_set]
        
        # Set C - Zoom siempre activo
        if self.current_tool_set == 2:
            self.modify_zoom(direction)
            return
        
        # Sets A, B, D - Usar propiedad activa
        if len(current_set["properties"]) == 0:
            self.log("⚠️ Este set no tiene propiedades")
            return
        
        current_property = current_set["properties"][self.current_property_index]
        action = current_property["action"]
        increment = current_property.get("increment", 1)  # Obtener incremento de la config
        
        if action:
            # Pasar tanto la dirección como el incremento
            action(direction, increment)
        else:
            self.log("⚠️ Función no implementada")
    
    # ========================================
    # GESTIÓN DE SETS
    # ========================================
    
    def change_tool_set(self, set_index):
        """Cambiar a un set específico (0=A, 1=B, 2=C, 3=D)"""
        if set_index < 0 or set_index > 3:
            return
        
        self.current_tool_set = set_index
        self.current_property_index = 0  # Reset a primera propiedad
        
        current_set = self.tool_sets[self.current_tool_set]
        
        self.log(f"🔄 Cambiado a SET {current_set['letter']} - {current_set['name']}")
        
        # Actualizar interfaz
        self.update_set_display()
        self.update_property_display()
        self.update_leds()
        
        # Mensajes especiales
        if self.current_tool_set == 2:
            self.log("ℹ️ Set C: BTN0 corto=Zoom100%, BTN0 sostenido=Ajustar, Encoder=Zoom")
        else:
            self.log(f"ℹ️ BTN0 para cambiar propiedad, Encoder para ajustar")
    
    # ========================================
    # FUNCIONES DEL SET A - COLOR PICKER
    # ========================================
    
    def execute_photoshop_script(self, script_name, increment):
        """Ejecutar un script JSX de Photoshop directamente en la instancia activa"""
        try:
            # Ruta al script
            script_path = os.path.join(os.path.dirname(__file__), 'scripts', script_name)
            
            # Leer el contenido del script
            with open(script_path, 'r', encoding='utf-8') as f:
                script_content = f.read()
            
            # Reemplazar el valor por defecto con el incremento específico
            # Buscar la línea que define increment y reemplazarla
            lines = script_content.split('\n')
            for i, line in enumerate(lines):
                if 'var increment = 5;' in line:
                    lines[i] = f'var increment = {increment};'
                    break
            
            script_content = '\n'.join(lines)
            
            # Intentar ejecutar usando COM (Windows)
            try:
                import win32com.client
                ps = win32com.client.Dispatch("Photoshop.Application")
                ps.DoJavaScript(script_content)
                return True
            except Exception as com_error:
                # Si COM falla, intentar guardar y ejecutar archivo
                temp_script_path = os.path.join(os.path.dirname(__file__), 'scripts', 'temp_script.jsx')
                with open(temp_script_path, 'w', encoding='utf-8') as f:
                    f.write(script_content)
                
                # Intentar abrir con la aplicación predeterminada
                os.startfile(temp_script_path)
                return True
                
        except Exception as e:
            self.log(f"⚠️ Error ejecutando script: {e}")
            return False
    
    def modify_hue(self, direction, increment=10):
        """Modificar matiz del color foreground usando script JSX"""
        try:
            # Calcular incremento usando el valor de configuración
            change = direction * increment
            self.execute_photoshop_script('changeHue.jsx', change)
            
            if direction > 0:
                self.log(f"🎨 Hue +{abs(change)}°")
            else:
                self.log(f"🎨 Hue {change}°")
        except Exception as e:
            self.log(f"⚠️ Error modificando Hue: {e}")
    
    def modify_saturation(self, direction, increment=5):
        """Modificar saturación del color foreground usando script JSX"""
        try:
            # Calcular incremento usando el valor de configuración
            change = direction * increment
            self.execute_photoshop_script('changeSaturation.jsx', change)
            
            if direction > 0:
                self.log(f"🌈 Saturación +{abs(change)}%")
            else:
                self.log(f"🌈 Saturación {change}%")
        except Exception as e:
            self.log(f"⚠️ Error modificando Saturación: {e}")
    
    def modify_brightness(self, direction, increment=5):
        """Modificar luminosidad del color foreground usando script JSX"""
        try:
            # Calcular incremento usando el valor de configuración
            change = direction * increment
            self.execute_photoshop_script('changeBrightness.jsx', change)
            
            if direction > 0:
                self.log(f"💡 Luminosidad +{abs(change)}%")
            else:
                self.log(f"💡 Luminosidad {change}%")
        except Exception as e:
            self.log(f"⚠️ Error modificando Luminosidad: {e}")
    
    def modify_color_opacity(self, direction):
        """Modificar opacidad de la capa usando script JSX"""
        try:
            # Calcular incremento (5% por paso)
            increment = direction * 5  # 5% por cada giro del encoder
            self.execute_photoshop_script('changeOpacity.jsx', increment)
            
            if direction > 0:
                self.log(f"👻 Opacidad Capa +{abs(increment)}%")
            else:
                self.log(f"👻 Opacidad Capa {increment}%")
        except Exception as e:
            self.log(f"⚠️ Error modificando Opacidad: {e}")
    
    # ========================================
    # FUNCIONES DEL SET B - PROPIEDADES PINCEL
    # ========================================
    
    def modify_brush_size(self, direction, increment=1):
        """Modificar tamaño de brocha/borrador"""
        try:
            # Presionar [ o ] varias veces según el incremento
            for _ in range(abs(increment)):
                if direction > 0:
                    pyautogui.press(']')
                else:
                    pyautogui.press('[')
            
            if direction > 0:
                self.log(f"🔧 Tamaño +{increment}")
            else:
                self.log(f"🔧 Tamaño -{increment}")
        except Exception as e:
            self.log(f"⚠️ Error modificando tamaño: {e}")
    
    def modify_brush_hardness(self, direction, increment=1):
        """Modificar dureza de brocha/borrador"""
        try:
            # Presionar { o } varias veces según el incremento
            for _ in range(abs(increment)):
                if direction > 0:
                    pyautogui.press('}')
                else:
                    pyautogui.press('{')
            
            if direction > 0:
                self.log(f"💎 Dureza +{increment}")
            else:
                self.log(f"💎 Dureza -{increment}")
        except Exception as e:
            self.log(f"⚠️ Error modificando dureza: {e}")
    
    def modify_brush_flow(self, direction, increment=10):
        """Modificar flujo de brocha/borrador (Shift + números)"""
        try:
            # Calcular el valor del flujo basado en la dirección e incremento
            current_flow = getattr(self, 'current_flow', 100)
            
            if direction > 0:
                current_flow = min(100, current_flow + increment)
            else:
                current_flow = max(0, current_flow - increment)
            
            self.current_flow = current_flow
            
            # Convertir a dígito para enviar
            if current_flow == 100:
                flow_key = '0'  # 0 = 100%
            else:
                flow_key = str(current_flow // 10)  # 1-9 para 10%-90%
            
            # Enviar Shift + número para flujo
            pyautogui.hotkey('shift', flow_key)
            self.log(f"🌊 Flujo: {current_flow}%")
            
        except Exception as e:
            self.log(f"⚠️ Error modificando flujo: {e}")
    
    def modify_brush_opacity(self, direction, increment=10):
        """Modificar opacidad de brocha/borrador (números directos)"""
        try:
            # Calcular el valor de opacidad basado en la dirección e incremento
            current_opacity = getattr(self, 'current_opacity', 100)
            
            if direction > 0:
                current_opacity = min(100, current_opacity + increment)
            else:
                current_opacity = max(0, current_opacity - increment)
            
            self.current_opacity = current_opacity
            
            # Convertir a dígito para enviar
            if current_opacity == 100:
                opacity_key = '0'  # 0 = 100%
            else:
                opacity_key = str(current_opacity // 10)  # 1-9 para 10%-90%
            
            # Enviar número directo para opacidad
            pyautogui.press(opacity_key)
            self.log(f"👻 Opacidad: {current_opacity}%")
            
        except Exception as e:
            self.log(f"⚠️ Error modificando opacidad: {e}")
    
    def activate_brush_tool(self):
        """Activar herramienta brocha en Photoshop"""
        try:
            pyautogui.press('b')
            self.log("🖌️ Brocha activada")
        except Exception as e:
            self.log(f"⚠️ Error activando brocha: {e}")
    
    def activate_eraser_tool(self):
        """Activar herramienta borrador en Photoshop"""
        try:
            pyautogui.press('e')
            self.log("🧹 Borrador activado")
        except Exception as e:
            self.log(f"⚠️ Error activando borrador: {e}")
    
    # ========================================
    # FUNCIONES DEL SET C - ZOOM CONTROL
    # ========================================
    
    def modify_zoom(self, direction, increment=5):
        """Modificar zoom con Alt + scroll de rueda del mouse"""
        try:
            # Mantener Alt presionado mientras se hace scroll
            pyautogui.keyDown('alt')
            
            # Calcular scroll basado en incremento (cada unidad = ~18 pixels de scroll)
            scroll_amount = increment * 18
            
            if direction > 0:
                pyautogui.scroll(scroll_amount)
                self.log(f"🔍 Zoom IN +{increment}%")
            else:
                pyautogui.scroll(-scroll_amount)
                self.log(f"🔍 Zoom OUT -{increment}%")
            
            pyautogui.keyUp('alt')
        except Exception as e:
            self.log(f"⚠️ Error Zoom: {e}")
    
    def zoom_100_percent(self, direction=None):
        """BTN1 - Zoom 100%"""
        try:
            pyautogui.hotkey('ctrl', '1')
            self.log("💯 Zoom 100%")
        except Exception as e:
            self.log(f"⚠️ Error Zoom 100%: {e}")
    
    def zoom_fit_screen(self, direction=None):
        """BTN2 - Llenar pantalla"""
        try:
            pyautogui.hotkey('ctrl', '0')
            self.log("🖥️ Llenar pantalla")
        except Exception as e:
            self.log(f"⚠️ Error Llenar pantalla: {e}")
    
    # ========================================
    # ACTUALIZACIÓN DE INTERFAZ
    # ========================================
    
    def update_set_display(self):
        """Actualizar los botones de SETS para mostrar cuál está activo"""
        current_set = self.tool_sets[self.current_tool_set]
        
        # Actualizar todos los botones de sets
        for i, btn in enumerate(self.set_buttons):
            if i == self.current_tool_set:
                # Set activo - resaltado
                btn.config(
                    bg=self.tool_sets[i]['color'],
                    fg='#ffffff',
                    relief='sunken'
                )
            else:
                # Sets inactivos - apagados
                btn.config(
                    bg='#4a4a4a',
                    fg='#888888',
                    relief='raised'
                )
    
    def update_property_display(self):
        """Actualizar el display de la PROPIEDAD activa y lista de propiedades"""
        current_set = self.tool_sets[self.current_tool_set]
        
        # Actualizar icono y nombre de propiedad actual
        if len(current_set["properties"]) > 0:
            current_property = current_set["properties"][self.current_property_index]
            self.tool_icon_label.config(
                text=current_property["icon"], 
                fg=current_set["color"]
            )
            self.tool_label.config(
                text=current_property["name"], 
                fg=current_set["color"]
            )
        else:
            # Set C o sets sin propiedades
            if self.current_tool_set == 2:
                self.tool_icon_label.config(text="🔍", fg=current_set["color"])
                self.tool_label.config(text="ZOOM CONTROL", fg=current_set["color"])
            else:
                self.tool_icon_label.config(text="❔", fg='#888888')
                self.tool_label.config(text="SIN PROPIEDADES", fg='#888888')
        
        # Actualizar lista de propiedades disponibles
        self.update_properties_list()
    
    def update_properties_list(self):
        """Actualizar la lista de propiedades disponibles"""
        # Limpiar lista anterior
        for widget in self.properties_list_frame.winfo_children():
            widget.destroy()
        
        current_set = self.tool_sets[self.current_tool_set]
        
        # Set C - caso especial
        if self.current_tool_set == 2:
            info_frame = tk.Frame(self.properties_list_frame, bg='#3c3c3c')
            info_frame.pack(pady=5)
            
            tk.Label(info_frame, 
                    text="🔍 Encoder: Zoom In/Out  |  BTN0 corto: Zoom 100%  |  BTN0 sostenido: Ajustar pantalla",
                    bg='#3c3c3c', fg='#aaaaaa', 
                    font=('Arial', 9)).pack()
            return
        
        # Sets A, B, D - mostrar propiedades
        if len(current_set["properties"]) == 0:
            tk.Label(self.properties_list_frame, 
                    text="Este set no tiene propiedades configuradas",
                    bg='#3c3c3c', fg='#666666', 
                    font=('Arial', 9, 'italic')).pack()
            return
        
        # Crear frame horizontal para propiedades
        props_container = tk.Frame(self.properties_list_frame, bg='#3c3c3c')
        props_container.pack()
        
        for i, prop in enumerate(current_set["properties"]):
            # Frame para cada propiedad
            prop_frame = tk.Frame(props_container, bg='#2a2a2a', relief='raised', bd=2)
            prop_frame.pack(side='left', padx=5, pady=5)
            
            # Resaltar la propiedad activa
            if i == self.current_property_index:
                prop_frame.config(bg=current_set["color"], relief='sunken', bd=3)
                text_color = '#ffffff'
            else:
                prop_frame.config(bg='#2a2a2a', relief='raised', bd=2)
                text_color = '#888888'
            
            # Contenido
            content = tk.Frame(prop_frame, bg=prop_frame['bg'])
            content.pack(padx=15, pady=8)
            
            # Icono
            tk.Label(content, 
                    text=prop["icon"],
                    bg=prop_frame['bg'], fg=text_color, 
                    font=('Arial', 20)).pack()
            
            # Nombre
            tk.Label(content, 
                    text=prop["name"],
                    bg=prop_frame['bg'], fg=text_color, 
                    font=('Arial', 9, 'bold')).pack()
    
    def update_leds(self):
        """Actualizar los LEDs del Arduino según el SET activo (no la propiedad)"""
        if not self.arduino or not self.running:
            return
        
        try:
            # Calcular número de LED antes de enviar comandos
            led_num = self.current_tool_set + 1  # 0→1, 1→2, 2→3, 3→4
            
            self.log(f"🔧 Apagando todos los LEDs...")
            # Apagar todos los LEDs primero
            self.send_arduino_command("LED_BTN:ALL_OFF", log_cmd=True)
            time.sleep(0.1)  # Esperar a que Arduino procese el comando
            
            self.log(f"🔧 Encendiendo LED {led_num} para SET {self.tool_sets[self.current_tool_set]['letter']}...")
            # Encender el LED correspondiente al SET activo
            # SET A = LED 1, SET B = LED 2, SET C = LED 3, SET D = LED 4
            self.send_arduino_command(f"LED_BTN:{led_num}:ON", log_cmd=True)
            self.log(f"💡 LED {led_num} encendido (SET {self.tool_sets[self.current_tool_set]['letter']})")
        
        except Exception as e:
            self.log(f"⚠️ Error actualizando LEDs: {e}")
    
    # ========================================
    # COMUNICACIÓN CON ARDUINO
    # ========================================
    
    def send_arduino_command(self, cmd, log_cmd=False):
        """Enviar comando al Arduino"""
        if self.arduino and self.running:
            try:
                self.arduino.write(f"{cmd}\n".encode())
                self.arduino.flush()  # Asegurar que se envía inmediatamente
                if log_cmd:
                    self.log(f"→ Arduino: {cmd}")
                time.sleep(0.02)  # Pausa para que Arduino procese
            except Exception as e:
                self.log(f"✗ Error enviando comando: {e}")
    
    # ========================================
    # UTILIDADES
    # ========================================
    
    def log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert('end', f"[{timestamp}] {message}\n")
        self.log_text.see('end')
        
        # Limitar líneas (mantener últimas 100)
        lines = int(self.log_text.index('end-1c').split('.')[0])
        if lines > 100:
            self.log_text.delete('1.0', '2.0')
    
    def test_leds(self):
        """Función de prueba para verificar LEDs"""
        if not self.arduino or not self.running:
            self.log("⚠️ Conecta el Arduino primero")
            return
        
        self.log("🧪 Iniciando prueba de LEDs...")
        
        # Apagar todos
        self.send_arduino_command("LED_BTN:ALL_OFF", log_cmd=True)
        time.sleep(0.5)
        
        # Probar cada LED individualmente
        for i in range(1, 5):
            self.log(f"🔵 Encendiendo LED {i}...")
            self.send_arduino_command(f"LED_BTN:{i}:ON", log_cmd=True)
            time.sleep(0.5)
            
            self.log(f"⚫ Apagando LED {i}...")
            self.send_arduino_command(f"LED_BTN:{i}:OFF", log_cmd=True)
            time.sleep(0.5)
        
        self.log("✅ Prueba de LEDs completada")
    
    def open_config_editor(self):
        """Abrir el editor de configuración"""
        try:
            self.log("⚙️ Abriendo editor de configuración...")
            subprocess.Popen([sys.executable, "config_editor.py"])
        except Exception as e:
            self.log(f"⚠️ Error abriendo editor: {e}")
            messagebox.showerror("Error", f"No se pudo abrir el editor:\n{e}")

def main():
    root = tk.Tk()
    app = PhotoshopControllerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()