import serial
import pyautogui
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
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
        
        # Estado del controlador
        self.current_tool_set = 0  # Set actual (A=0, B=1) - Inicia con Set A
        self.selected_function = None  # Función seleccionada actualmente
        self.current_mode = "NONE"  # NONE, BTN1, BTN2, BTN3, BTN4
        self.selected_brush_tool = "BRUSH"  # Herramienta de pincel actual (BRUSH o ERASER)
        
        # Variables para Set B - Propiedades del pincel
        self.current_opacity = 100  # Opacidad actual (0-100)
        self.current_flow = 100     # Flujo actual (0-100)
        
        # Configuración de sets
        self.tool_sets = {
            0: {  # Set A - Color Picker
                "letter": "A",
                "color": "#ff6b00",
                "name": "COLOR PICKER",
                "functions": [
                    {"name": "HUE", "icon": "🎨", "action": self.modify_hue},
                    {"name": "SATURACIÓN", "icon": "🌈", "action": self.modify_saturation},
                    {"name": "LUMINOSIDAD", "icon": "💡", "action": self.modify_brightness},
                    {"name": "OPACIDAD", "icon": "👻", "action": self.modify_color_opacity}
                ]
            },
            1: {  # Set B - Propiedades de Pincel
                "letter": "B", 
                "color": "#00ff88",
                "name": "PROPIEDADES PINCEL",
                "functions": [
                    {"name": "TAMAÑO", "icon": "🔧", "action": self.modify_brush_size},
                    {"name": "OPACIDAD", "icon": "👻", "action": self.modify_brush_opacity},
                    {"name": "FLUJO", "icon": "🌊", "action": self.modify_brush_flow},
                    {"name": "DUREZA", "icon": "💎", "action": self.modify_brush_hardness}
                ]
            },
            2: {  # Set C - Zoom Control
                "letter": "C",
                "color": "#6666ff",
                "name": "ZOOM CONTROL",
                "functions": [
                    {"name": "ZOOM 100%", "icon": "�", "action": self.zoom_100_percent},
                    {"name": "LLENAR PANT.", "icon": "�️", "action": self.zoom_fit_screen},
                    {"name": "ZOOM", "icon": "🔍", "action": self.modify_zoom},
                    {"name": "ZOOM", "icon": "🔍", "action": self.modify_zoom}
                ]
            }
        }
        
        # Colores
        self.bg_color = '#2b2b2b'
        self.fg_color = '#ffffff'
        self.accent_color = '#0078d7'
        self.active_color = '#00ff00'
        
        self.create_widgets()
        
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
        
        # ========== FRAME - FUNCIÓN ACTUAL ==========
        tool_frame = tk.Frame(self.root, bg='#3c3c3c', relief='raised', bd=3)
        tool_frame.pack(pady=10, padx=20, fill='both')
        
        tool_header = tk.Frame(tool_frame, bg='#3c3c3c')
        tool_header.pack(pady=5)
        
        tk.Label(tool_header, text="FUNCIÓN SELECCIONADA", 
                bg='#3c3c3c', fg=self.fg_color, 
                font=('Arial', 12, 'bold')).pack(side='left')
        
        # Indicador del set actual
        self.set_indicator = tk.Label(tool_header, text=f"SET {self.tool_sets[0]['letter']} - {self.tool_sets[0]['name']}", 
                                     bg='#3c3c3c', fg=self.tool_sets[0]['color'], 
                                     font=('Arial', 10, 'bold'))
        self.set_indicator.pack(side='right', padx=10)
        
        tool_display = tk.Frame(tool_frame, bg='#3c3c3c')
        tool_display.pack()
        
        self.tool_icon_label = tk.Label(tool_display, 
                                        text="❔",
                                        bg='#3c3c3c', fg='#888888', 
                                        font=('Arial', 40))
        self.tool_icon_label.pack(side='left', padx=10)
        
        self.tool_label = tk.Label(tool_display, 
                                   text="NINGUNA",
                                   bg='#3c3c3c', fg='#888888', 
                                   font=('Arial', 28, 'bold'))
        self.tool_label.pack(side='left', padx=10, pady=20)
        
        # ========== FRAME - MODO ACTIVO ==========
        mode_frame = tk.Frame(self.root, bg='#3c3c3c', relief='raised', bd=3)
        mode_frame.pack(pady=10, padx=20, fill='both')
        
        tk.Label(mode_frame, text="MODO ACTIVO", 
                bg='#3c3c3c', fg=self.fg_color, 
                font=('Arial', 12, 'bold')).pack(pady=10)
        
        self.mode_label = tk.Label(mode_frame, text="NINGUNO", 
                                   bg='#3c3c3c', fg='#888888', 
                                   font=('Arial', 20, 'bold'))
        self.mode_label.pack(pady=15)
        
        # ========== FRAME - INDICADORES DE BOTONES ==========
        buttons_frame = tk.Frame(self.root, bg=self.bg_color)
        buttons_frame.pack(pady=10, padx=20, fill='both')
        
        buttons_header = tk.Frame(buttons_frame, bg=self.bg_color)
        buttons_header.pack(pady=5)
        
        tk.Label(buttons_header, text="FUNCIONES", 
                bg=self.bg_color, fg=self.fg_color, 
                font=('Arial', 12, 'bold')).pack(side='left')
        
        # Grid de botones (2x2)
        btn_grid = tk.Frame(buttons_frame, bg=self.bg_color)
        btn_grid.pack()
        
        self.btn_indicators = []
        
        for i in range(4):
            row = i // 2
            col = i % 2
            
            btn_frame = tk.Frame(btn_grid, bg='#4a4a4a', relief='raised', bd=2)
            btn_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
            
            # Configurar peso de columnas para expansión uniforme
            btn_grid.columnconfigure(col, weight=1)
            
            # Contenido del botón
            content_frame = tk.Frame(btn_frame, bg='#4a4a4a')
            content_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            # Número del botón
            btn_num = tk.Label(content_frame, text=f"BTN{i+1}", 
                             bg='#4a4a4a', fg='#999999', 
                             font=('Arial', 8, 'bold'))
            btn_num.pack()
            
            # Icono de la función
            function_icon = tk.Label(content_frame, 
                               text=self.tool_sets[self.current_tool_set]["functions"][i]["icon"], 
                               bg='#4a4a4a', fg='#666666', 
                               font=('Arial', 20))
            function_icon.pack()
            
            # Nombre de la función
            function_name = tk.Label(content_frame, 
                               text=self.tool_sets[self.current_tool_set]["functions"][i]["name"], 
                               bg='#4a4a4a', fg=self.fg_color, 
                               font=('Arial', 9, 'bold'))
            function_name.pack()
            
            self.btn_indicators.append({
                "icon": function_icon,
                "name": function_name,
                "frame": btn_frame,
                "index": i
            })
        
        # ========== FRAME - BOTÓN SWITCH (BTN0) ==========
        switch_frame = tk.Frame(buttons_frame, bg='#5a3a1a', relief='raised', bd=3)
        switch_frame.pack(pady=10, fill='x')
        
        tk.Label(switch_frame, text="BTN0 (CAMBIO SET)", 
                bg='#5a3a1a', fg='#ffcc00', 
                font=('Arial', 10, 'bold')).pack(side='left', padx=10, pady=8)
        
        tk.Label(switch_frame, text="Presiona para cambiar entre Color Picker, Propiedades y Zoom", 
                bg='#5a3a1a', fg='#ffffff', 
                font=('Arial', 9)).pack(side='left', padx=10)
        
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
        self.update_function_buttons()
        self.update_function_display()
        self.update_mode_display()
        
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
            self.log(f"ℹ️ Set B: Selecciona herramienta con B/E antes de usar")
            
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
        # Eventos de botones
        if line.startswith("BTN:"):
            btn_num = int(line.split(':')[1])
            self.handle_button_press(btn_num)
            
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
        """BTN0=Cambio de set, BTN1-4=Selección de función"""
        
        if btn_num == 0:
            # BTN0 - Cambio de set
            self.change_tool_set()
        else:
            # BTN1-4 - Selección de función del set actual
            self.select_function(btn_num - 1)
    
    def handle_encoder_rotation(self, direction):
        """direction: 1=derecha, -1=izquierda"""
        
        # Set C - Zoom directo siempre (sin importar botones seleccionados)
        if self.current_tool_set == 2:
            self.modify_zoom(direction)
            return
        
        # Sets A y B - Requieren selección de función
        if self.selected_function:
            # Hay una función seleccionada - ejecutar acción
            action = self.selected_function["action"]
            action(direction)
        else:
            # No hay función seleccionada
            self.log("⚠️ Selecciona una función primero (BTN1-4)")
    
    # ========================================
    # GESTIÓN DE SETS
    # ========================================
    
    def change_tool_set(self):
        """Cambiar al siguiente set (A -> B -> C -> A)"""
        self.current_tool_set = (self.current_tool_set + 1) % 3  # Ahora 3 sets
        current_set = self.tool_sets[self.current_tool_set]
        
        self.log(f"🔄 Cambiado a SET {current_set['letter']} - {current_set['name']}")
        
        # Actualizar indicador del set
        self.set_indicator.config(
            text=f"SET {current_set['letter']} - {current_set['name']}", 
            fg=current_set['color']
        )
        
        # Actualizar botones con las nuevas funciones
        self.update_function_buttons()
        
        # Deseleccionar función actual
        self.selected_function = None
        self.update_function_display()
        self.update_mode_display()
        
        # Inicializar valores por defecto para Set B
        if self.current_tool_set == 1:
            self.current_opacity = 100
            self.current_flow = 100
            self.log("ℹ️ Set B: Usa B/E para seleccionar herramienta primero")
        elif self.current_tool_set == 2:
            self.log("ℹ️ Set C: BTN1=Zoom100%, BTN2=LlenarPant., Encoder=Zoom directo")
    
    def select_function(self, function_index):
        """Seleccionar función del set actual"""
        current_set = self.tool_sets[self.current_tool_set]
        function = current_set["functions"][function_index]
        
        # Set C - Botones 1 y 2 ejecutan acción directa sin quedarse seleccionados
        if self.current_tool_set == 2 and function_index in [0, 1]:
            self.log(f"🎯 Ejecutando: {function['icon']} {function['name']}")
            # Ejecutar la acción directamente
            action = function["action"]
            action()  # Sin parámetro direction
            # No seleccionar la función, mantener estado anterior
            return
        
        # Para otros sets o botones 3-4 del Set C: comportamiento normal
        self.selected_function = function
        self.current_mode = f"BTN{function_index + 1}"
        
        self.log(f"🎯 Seleccionada: {function['icon']} {function['name']}")
        
        # Actualizar interfaz
        self.update_function_display()
        self.update_mode_display()
        self.update_button_indicators()
    
    # ========================================
    # FUNCIONES DEL SET A - COLOR PICKER
    # ========================================
    
    def modify_hue(self, direction):
        """Modificar matiz del color foreground"""
        try:
            steps = abs(direction) * 3
            if direction > 0:
                for _ in range(steps):
                    pyautogui.press('right')
                self.log(f"🎨 Hue +{steps}")
            else:
                for _ in range(steps):
                    pyautogui.press('left')
                self.log(f"🎨 Hue -{steps}")
        except Exception as e:
            self.log(f"⚠️ Error modificando Hue: {e}")
    
    def modify_saturation(self, direction):
        """Modificar saturación del color foreground"""
        try:
            steps = abs(direction) * 3
            if direction > 0:
                for _ in range(steps):
                    pyautogui.press('up')
                self.log(f"🌈 Saturación +{steps}")
            else:
                for _ in range(steps):
                    pyautogui.press('down')
                self.log(f"🌈 Saturación -{steps}")
        except Exception as e:
            self.log(f"⚠️ Error modificando Saturación: {e}")
    
    def modify_brightness(self, direction):
        """Modificar luminosidad del color foreground"""
        try:
            steps = abs(direction) * 3
            if direction > 0:
                for _ in range(steps):
                    pyautogui.hotkey('shift', 'up')
                self.log(f"💡 Luminosidad +{steps}")
            else:
                for _ in range(steps):
                    pyautogui.hotkey('shift', 'down')
                self.log(f"💡 Luminosidad -{steps}")
        except Exception as e:
            self.log(f"⚠️ Error modificando Luminosidad: {e}")
    
    def modify_color_opacity(self, direction):
        """Modificar opacidad del color"""
        try:
            steps = abs(direction) * 5
            if direction > 0:
                for _ in range(steps):
                    pyautogui.hotkey('ctrl', 'up')
                self.log(f"👻 Opacidad Color +{steps}")
            else:
                for _ in range(steps):
                    pyautogui.hotkey('ctrl', 'down')
                self.log(f"👻 Opacidad Color -{steps}")
        except Exception as e:
            self.log(f"⚠️ Error modificando Opacidad Color: {e}")
    
    # ========================================
    # FUNCIONES DEL SET B - PROPIEDADES PINCEL
    # ========================================
    
    def modify_brush_size(self, direction):
        """BTN1 - Modificar tamaño de brocha/borrador"""
        try:
            if direction > 0:
                pyautogui.press(']')
                self.log(f"🔧 Tamaño MÁS GRANDE")
            else:
                pyautogui.press('[')
                self.log(f"🔧 Tamaño MÁS PEQUEÑO")
        except Exception as e:
            self.log(f"⚠️ Error modificando tamaño: {e}")
    
    def modify_brush_hardness(self, direction):
        """BTN4 - Modificar dureza de brocha/borrador"""
        try:
            if direction > 0:
                pyautogui.press('}')
                self.log(f"💎 Dureza MÁS DURA")
            else:
                pyautogui.press('{')
                self.log(f"💎 Dureza MÁS SUAVE")
        except Exception as e:
            self.log(f"⚠️ Error modificando dureza: {e}")
    
    def modify_brush_flow(self, direction):
        """BTN3 - Modificar flujo de brocha/borrador (Shift + números)"""
        try:
            # Calcular el valor del flujo basado en la dirección
            # Usaremos incrementos/decrementos de 10%
            current_flow = getattr(self, 'current_flow', 100)  # Valor por defecto
            
            if direction > 0:
                current_flow = min(100, current_flow + 10)
            else:
                current_flow = max(0, current_flow - 10)
            
            self.current_flow = current_flow
            
            # Convertir a dígito para enviar
            if current_flow == 100:
                flow_key = '0'  # 0 = 100%
            else:
                flow_key = str(current_flow // 10)  # 1-9 para 10%-90%
            
            # Enviar Shift + número para flujo
            pyautogui.hotkey('shift', flow_key)
            self.log(f"� Flujo: {current_flow}%")
            
        except Exception as e:
            self.log(f"⚠️ Error modificando flujo: {e}")
    
    def modify_brush_opacity(self, direction):
        """BTN2 - Modificar opacidad de brocha/borrador (números directos)"""
        try:
            # Calcular el valor de opacidad basado en la dirección
            # Usaremos incrementos/decrementos de 10%
            current_opacity = getattr(self, 'current_opacity', 100)  # Valor por defecto
            
            if direction > 0:
                current_opacity = min(100, current_opacity + 10)
            else:
                current_opacity = max(0, current_opacity - 10)
            
            self.current_opacity = current_opacity
            
            # Convertir a dígito para enviar
            if current_opacity == 100:
                opacity_key = '0'  # 0 = 100%
            else:
                opacity_key = str(current_opacity // 10)  # 1-9 para 10%-90%
            
            # Enviar número directo para opacidad
            pyautogui.press(opacity_key)
            self.log(f"� Opacidad: {current_opacity}%")
            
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
    
    def modify_zoom(self, direction):
        """Modificar zoom con Alt + scroll de rueda del mouse"""
        try:
            # Mantener Alt presionado mientras se hace scroll
            pyautogui.keyDown('alt')
            
            if direction > 0:
                pyautogui.scroll(90)  # Scroll más amplio para ~5% zoom in
                self.log("🔍 Zoom IN (Alt + Scroll)")
            else:
                pyautogui.scroll(-90)  # Scroll más amplio para ~5% zoom out
                self.log("🔍 Zoom OUT (Alt + Scroll)")
            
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
    
    def update_function_buttons(self):
        """Actualizar los botones con las funciones del set actual"""
        current_set = self.tool_sets[self.current_tool_set]
        
        for i, btn_ind in enumerate(self.btn_indicators):
            function = current_set["functions"][i]
            btn_ind["icon"].config(text=function["icon"])
            btn_ind["name"].config(text=function["name"])
            # Resetear colores
            btn_ind["icon"].config(fg='#666666')
            btn_ind["frame"].config(bg='#4a4a4a')
    
    def update_function_display(self):
        """Actualizar el display de la función seleccionada"""
        if self.selected_function:
            self.tool_icon_label.config(
                text=self.selected_function["icon"], 
                fg=self.tool_sets[self.current_tool_set]["color"]
            )
            self.tool_label.config(
                text=self.selected_function["name"], 
                fg=self.tool_sets[self.current_tool_set]["color"]
            )
        else:
            self.tool_icon_label.config(text="❔", fg='#888888')
            self.tool_label.config(text="NINGUNA", fg='#888888')
    
    def update_mode_display(self):
        """Actualizar el display del modo activo"""
        if self.selected_function:
            self.mode_label.config(
                text=f"MODIFICANDO: {self.selected_function['name']}", 
                fg=self.tool_sets[self.current_tool_set]["color"]
            )
            self.send_arduino_command("LED:ON")
        else:
            self.mode_label.config(text="NINGUNA SELECCIONADA", fg='#888888')
            self.send_arduino_command("LED:OFF")
    
    def update_button_indicators(self):
        """Actualizar indicadores visuales de los botones"""
        current_set = self.tool_sets[self.current_tool_set]
        
        for btn_ind in self.btn_indicators:
            btn_index = btn_ind["index"]
            
            # Si esta función está seleccionada
            if (self.selected_function and 
                self.selected_function == current_set["functions"][btn_index]):
                btn_ind["icon"].config(fg=current_set["color"])
                btn_ind["frame"].config(bg='#5a5a5a')
            else:
                btn_ind["icon"].config(fg='#666666')
                btn_ind["frame"].config(bg='#4a4a4a')
    
    # ========================================
    # COMUNICACIÓN CON ARDUINO
    # ========================================
    
    def send_arduino_command(self, cmd):
        if self.arduino and self.running:
            try:
                self.arduino.write(f"{cmd}\n".encode())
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

def main():
    root = tk.Tk()
    app = PhotoshopControllerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()