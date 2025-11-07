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
        self.root.title("Photoshop Controller v2.1")
        self.root.geometry("600x750")
        self.root.resizable(False, False)
        self.root.configure(bg='#2b2b2b')
        
        self.arduino = None
        self.running = False
        
        # Estado del controlador
        self.current_tool = 0  # Índice de herramienta actual
        self.current_mode = "NONE"  # NONE, BTN1, BTN2, BTN3, BTN4, TOOL_CHANGE
        self.tool_change_mode = False
        
        # Configuración de herramientas
        self.tools = [
            {"name": "BRUSH", "key": "b", "icon": "🖌️"},
            {"name": "ERASER", "key": "e", "icon": "🧹"},
            {"name": "MOVE", "key": "v", "icon": "✋"},
            {"name": "LASSO", "key": "l", "icon": "⭕"},
            {"name": "WAND", "key": "w", "icon": "🪄"},
            {"name": "CROP", "key": "c", "icon": "✂️"},
            {"name": "EYEDROP", "key": "i", "icon": "💧"},
            {"name": "CLONE", "key": "s", "icon": "📋"},
            {"name": "GRADIENT", "key": "g", "icon": "🌈"},
            {"name": "TEXT", "key": "t", "icon": "📝"},
        ]
        
        # Configuración de botones
        self.button_config = [
            {"name": "ZOOM", "action": self.handle_zoom},
            {"name": "BRUSH SIZE", "action": self.handle_brush_size},
            {"name": "HUE", "action": self.handle_hue},
            {"name": "SATURATION", "action": self.handle_saturation},
        ]
        
        # Colores
        self.bg_color = '#2b2b2b'
        self.fg_color = '#ffffff'
        self.accent_color = '#0078d7'
        self.active_color = '#00ff00'
        self.tool_change_color = '#ff9900'
        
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
        
        # ========== FRAME - HERRAMIENTA ACTUAL ==========
        tool_frame = tk.Frame(self.root, bg='#3c3c3c', relief='raised', bd=3)
        tool_frame.pack(pady=10, padx=20, fill='both')
        
        tk.Label(tool_frame, text="HERRAMIENTA ACTUAL", 
                bg='#3c3c3c', fg=self.fg_color, 
                font=('Arial', 12, 'bold')).pack(pady=10)
        
        tool_display = tk.Frame(tool_frame, bg='#3c3c3c')
        tool_display.pack()
        
        self.tool_icon_label = tk.Label(tool_display, 
                                        text=self.tools[0]["icon"],
                                        bg='#3c3c3c', fg=self.active_color, 
                                        font=('Arial', 40))
        self.tool_icon_label.pack(side='left', padx=10)
        
        self.tool_label = tk.Label(tool_display, 
                                   text=self.tools[0]["name"],
                                   bg='#3c3c3c', fg=self.active_color, 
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
        
        tk.Label(buttons_frame, text="BOTONES", 
                bg=self.bg_color, fg=self.fg_color, 
                font=('Arial', 12, 'bold')).pack(pady=5)
        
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
            
            indicator = tk.Label(btn_frame, text="●", 
                               bg='#4a4a4a', fg='#666666', 
                               font=('Arial', 20))
            indicator.pack(side='left', padx=10)
            
            btn_num = tk.Label(btn_frame, text=f"BTN{i+1}", 
                             bg='#4a4a4a', fg='#999999', 
                             font=('Arial', 9, 'bold'))
            btn_num.pack(side='left', padx=2)
            
            label = tk.Label(btn_frame, text=self.button_config[i]["name"], 
                           bg='#4a4a4a', fg=self.fg_color, 
                           font=('Arial', 10, 'bold'))
            label.pack(side='left', padx=5, pady=10)
            
            self.btn_indicators.append({
                "indicator": indicator,
                "label": label,
                "frame": btn_frame,
                "index": i
            })
        
        # ========== FRAME - BOTÓN SWITCH (BTN0) ==========
        switch_frame = tk.Frame(buttons_frame, bg='#5a3a1a', relief='raised', bd=3)
        switch_frame.pack(pady=10, fill='x')
        
        tk.Label(switch_frame, text="BTN0 (SWITCH)", 
                bg='#5a3a1a', fg='#ffcc00', 
                font=('Arial', 10, 'bold')).pack(side='left', padx=10, pady=8)
        
        tk.Label(switch_frame, text="Presiona para cambiar herramientas", 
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
        """BTN0=Switch del encoder, BTN1-4=Botones externos"""
        
        if btn_num == 0:
            # BTN0 - Switch del encoder: Alternar modo cambio de herramienta
            self.toggle_tool_change_mode()
        else:
            # BTN1-4 - Botones externos
            if self.tool_change_mode:
                # Salir del modo cambio de herramienta
                self.exit_tool_change_mode()
            else:
                # Alternar modo del botón
                self.toggle_button_mode(btn_num)
    
    def handle_encoder_rotation(self, direction):
        """direction: 1=derecha, -1=izquierda"""
        
        if self.tool_change_mode:
            # Modo cambio de herramienta
            self.change_tool(direction)
        else:
            # Modo normal - ejecutar acción según botón activo
            self.execute_current_action(direction)
    
    # ========================================
    # MODO CAMBIO DE HERRAMIENTA
    # ========================================
    
    def toggle_tool_change_mode(self):
        self.tool_change_mode = not self.tool_change_mode
        
        if self.tool_change_mode:
            self.enter_tool_change_mode()
        else:
            self.exit_tool_change_mode()
    
    def enter_tool_change_mode(self):
        self.log("🔧 Modo CAMBIO DE HERRAMIENTA activado")
        self.mode_label.config(text="CAMBIO HERRAM.", fg=self.tool_change_color)
        self.send_arduino_command("LED:ON")
        
        # Desactivar indicadores de botones
        for btn_ind in self.btn_indicators:
            btn_ind["indicator"].config(fg='#666666')
    
    def exit_tool_change_mode(self):
        self.tool_change_mode = False
        self.log("✓ Modo CAMBIO DE HERRAMIENTA desactivado")
        self.update_mode_display()
        self.update_button_indicators()
    
    def change_tool(self, direction):
        # Cambiar herramienta
        self.current_tool = (self.current_tool + direction) % len(self.tools)
        
        tool = self.tools[self.current_tool]
        self.log(f"🔧 Herramienta: {tool['icon']} {tool['name']}")
        
        # Actualizar display
        self.tool_icon_label.config(text=tool["icon"])
        self.tool_label.config(text=tool["name"])
        
        # Enviar tecla a Photoshop
        try:
            pyautogui.press(tool["key"])
        except Exception as e:
            self.log(f"⚠️ Error al cambiar herramienta: {e}")
    
    # ========================================
    # MODO BOTONES
    # ========================================
    
    def toggle_button_mode(self, btn_num):
        """Alternar modo del botón (BTN1-4 = índice 0-3)"""
        btn_index = btn_num - 1
        btn_name = self.button_config[btn_index]["name"]
        
        # Si ya está activo, desactivar
        if self.current_mode == f"BTN{btn_num}":
            self.current_mode = "NONE"
            self.log(f"⊗ Modo {btn_name} desactivado")
            self.send_arduino_command("LED:OFF")
        else:
            # Activar este modo
            self.current_mode = f"BTN{btn_num}"
            self.log(f"✓ Modo {btn_name} activado")
            self.send_arduino_command("LED:ON")
        
        self.update_mode_display()
        self.update_button_indicators()
    
    def execute_current_action(self, direction):
        """Ejecutar acción según el modo activo"""
        if self.current_mode == "NONE":
            return
        
        # Obtener índice del botón (BTN1-4 = índice 0-3)
        btn_num = int(self.current_mode[3:])
        btn_index = btn_num - 1
        
        # Ejecutar acción
        action = self.button_config[btn_index]["action"]
        action(direction)
    
    # ========================================
    # ACCIONES DE LOS BOTONES
    # ========================================
    
    def handle_zoom(self, direction):
        """BTN1 - Zoom"""
        try:
            if direction > 0:
                pyautogui.hotkey('ctrl', '=')
                self.log("🔍 Zoom IN")
            else:
                pyautogui.hotkey('ctrl', '-')
                self.log("🔍 Zoom OUT")
        except Exception as e:
            self.log(f"⚠️ Error Zoom: {e}")
    
    def handle_brush_size(self, direction):
        """BTN2 - Tamaño de pincel"""
        try:
            if direction > 0:
                pyautogui.press(']')
                self.log("🖌️ Pincel MÁS GRANDE")
            else:
                pyautogui.press('[')
                self.log("🖌️ Pincel MÁS PEQUEÑO")
        except Exception as e:
            self.log(f"⚠️ Error Brush: {e}")
    
    def handle_hue(self, direction):
        """BTN3 - Matiz (Hue)"""
        try:
            steps = abs(direction) * 5
            if direction > 0:
                for _ in range(steps):
                    pyautogui.press('right')
                self.log(f"🎨 Hue +{steps}")
            else:
                for _ in range(steps):
                    pyautogui.press('left')
                self.log(f"🎨 Hue -{steps}")
        except Exception as e:
            self.log(f"⚠️ Error Hue: {e}")
    
    def handle_saturation(self, direction):
        """BTN4 - Saturación"""
        try:
            steps = abs(direction) * 5
            if direction > 0:
                for _ in range(steps):
                    pyautogui.press('up')
                self.log(f"💧 Saturación +{steps}")
            else:
                for _ in range(steps):
                    pyautogui.press('down')
                self.log(f"💧 Saturación -{steps}")
        except Exception as e:
            self.log(f"⚠️ Error Saturación: {e}")
    
    # ========================================
    # ACTUALIZACIÓN DE INTERFAZ
    # ========================================
    
    def update_mode_display(self):
        if self.current_mode == "NONE":
            self.mode_label.config(text="NINGUNO", fg='#888888')
            self.send_arduino_command("LED:OFF")
        elif self.current_mode.startswith("BTN"):
            btn_num = int(self.current_mode[3:])
            btn_name = self.button_config[btn_num - 1]["name"]
            self.mode_label.config(text=btn_name, fg=self.active_color)
            self.send_arduino_command("LED:ON")
    
    def update_button_indicators(self):
        for btn_ind in self.btn_indicators:
            btn_num = btn_ind["index"] + 1
            
            if self.current_mode == f"BTN{btn_num}":
                btn_ind["indicator"].config(fg=self.active_color)
            else:
                btn_ind["indicator"].config(fg='#666666')
    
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