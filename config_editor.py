"""
CONFIG EDITOR - Editor de Configuración
Permite personalizar los SETs y propiedades del controlador
"""

import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
import json
import os
import shutil
from datetime import datetime

class ConfigEditor:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🎮 Editor de Configuración - Encoder Controller")
        self.root.geometry("1200x800")
        self.root.configure(bg="#1e1e1e")
        
        # Archivo de configuración
        self.config_file = "config.json"
        self.config = self.load_config()
        
        # Variables
        self.current_set = tk.StringVar(value="0")
        self.selected_property_index = None
        
        # Construir interfaz
        self.build_ui()
        self.load_set_data()
        
    def load_config(self):
        """Cargar configuración desde JSON"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            messagebox.showerror("Error", f"No se encontró {self.config_file}")
            return None
    
    def save_config(self):
        """Guardar configuración a JSON"""
        try:
            # Hacer backup
            if os.path.exists(self.config_file):
                backup_name = f"config_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                shutil.copy2(self.config_file, backup_name)
            
            # Guardar
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            
            messagebox.showinfo("✅ Guardado", "Configuración guardada correctamente")
            return True
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar: {e}")
            return False
    
    def build_ui(self):
        """Construir interfaz de usuario"""
        
        # ============ PANEL SUPERIOR: Selector de SET ============
        top_frame = tk.Frame(self.root, bg="#2d2d2d", height=100)
        top_frame.pack(fill=tk.X, padx=10, pady=10)
        top_frame.pack_propagate(False)
        
        tk.Label(
            top_frame,
            text="SELECCIONAR SET",
            font=("Arial", 14, "bold"),
            bg="#2d2d2d",
            fg="#ffffff"
        ).pack(pady=5)
        
        # Botones de SET
        btn_frame = tk.Frame(top_frame, bg="#2d2d2d")
        btn_frame.pack(pady=5)
        
        for set_id in ["0", "1", "2", "3"]:
            set_data = self.config["tool_sets"][set_id]
            btn = tk.Button(
                btn_frame,
                text=f"SET {set_data['letter']} - {set_data['name']}",
                font=("Arial", 12, "bold"),
                bg=set_data['color'],
                fg="#000000",
                width=25,
                height=2,
                command=lambda sid=set_id: self.select_set(sid)
            )
            btn.pack(side=tk.LEFT, padx=5)
        
        # ============ PANEL CENTRAL: Dividido en 2 columnas ============
        center_frame = tk.Frame(self.root, bg="#1e1e1e")
        center_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # -------- COLUMNA IZQUIERDA: Info del SET --------
        left_frame = tk.LabelFrame(
            center_frame,
            text="📝 CONFIGURACIÓN DEL SET",
            font=("Arial", 12, "bold"),
            bg="#2d2d2d",
            fg="#ffffff",
            labelanchor="n"
        )
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Nombre del SET
        name_frame = tk.Frame(left_frame, bg="#2d2d2d")
        name_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(
            name_frame,
            text="Nombre del SET:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="#ffffff"
        ).pack(anchor=tk.W)
        
        self.set_name_entry = tk.Entry(
            name_frame,
            font=("Arial", 14, "bold"),
            bg="#3d3d3d",
            fg="#ffffff",
            insertbackground="#ffffff"
        )
        self.set_name_entry.pack(fill=tk.X, pady=5)
        
        # Color del SET
        color_frame = tk.Frame(left_frame, bg="#2d2d2d")
        color_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(
            color_frame,
            text="Color del SET:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="#ffffff"
        ).pack(anchor=tk.W)
        
        color_btn_frame = tk.Frame(color_frame, bg="#2d2d2d")
        color_btn_frame.pack(fill=tk.X, pady=5)
        
        self.color_preview = tk.Label(
            color_btn_frame,
            text="     ",
            font=("Arial", 14),
            bg="#ff6b00",
            width=5
        )
        self.color_preview.pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            color_btn_frame,
            text="Cambiar Color",
            font=("Arial", 11),
            bg="#4a4a4a",
            fg="#ffffff",
            command=self.change_color
        ).pack(side=tk.LEFT, padx=5)
        
        # -------- LISTA DE PROPIEDADES --------
        props_frame = tk.LabelFrame(
            left_frame,
            text="🔧 PROPIEDADES",
            font=("Arial", 11, "bold"),
            bg="#2d2d2d",
            fg="#ffffff"
        )
        props_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbar
        props_scroll = tk.Scrollbar(props_frame)
        props_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.props_listbox = tk.Listbox(
            props_frame,
            font=("Consolas", 11),
            bg="#3d3d3d",
            fg="#ffffff",
            selectbackground="#ff6b00",
            selectforeground="#000000",
            yscrollcommand=props_scroll.set,
            height=10
        )
        self.props_listbox.pack(fill=tk.BOTH, expand=True)
        props_scroll.config(command=self.props_listbox.yview)
        
        self.props_listbox.bind('<<ListboxSelect>>', self.on_property_select)
        
        # Botones de gestión de propiedades
        props_btn_frame = tk.Frame(left_frame, bg="#2d2d2d")
        props_btn_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(
            props_btn_frame,
            text="➕ Agregar",
            font=("Arial", 10),
            bg="#4a9d4a",
            fg="#ffffff",
            command=self.add_property
        ).pack(side=tk.LEFT, padx=2)
        
        tk.Button(
            props_btn_frame,
            text="🗑️ Eliminar",
            font=("Arial", 10),
            bg="#d94a4a",
            fg="#ffffff",
            command=self.delete_property
        ).pack(side=tk.LEFT, padx=2)
        
        tk.Button(
            props_btn_frame,
            text="⬆️ Subir",
            font=("Arial", 10),
            bg="#4a7ad9",
            fg="#ffffff",
            command=self.move_property_up
        ).pack(side=tk.LEFT, padx=2)
        
        tk.Button(
            props_btn_frame,
            text="⬇️ Bajar",
            font=("Arial", 10),
            bg="#4a7ad9",
            fg="#ffffff",
            command=self.move_property_down
        ).pack(side=tk.LEFT, padx=2)
        
        # -------- COLUMNA DERECHA: Editor de Propiedad --------
        right_frame = tk.LabelFrame(
            center_frame,
            text="✏️ EDITAR PROPIEDAD",
            font=("Arial", 12, "bold"),
            bg="#2d2d2d",
            fg="#ffffff",
            labelanchor="n"
        )
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # Nombre de la propiedad
        tk.Label(
            right_frame,
            text="Nombre:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="#ffffff"
        ).pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        self.prop_name_entry = tk.Entry(
            right_frame,
            font=("Arial", 12),
            bg="#3d3d3d",
            fg="#ffffff",
            insertbackground="#ffffff"
        )
        self.prop_name_entry.pack(fill=tk.X, padx=10, pady=5)
        
        # Icono
        tk.Label(
            right_frame,
            text="Icono:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="#ffffff"
        ).pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        icon_frame = tk.Frame(right_frame, bg="#2d2d2d")
        icon_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.prop_icon_entry = tk.Entry(
            icon_frame,
            font=("Arial", 12),
            bg="#3d3d3d",
            fg="#ffffff",
            insertbackground="#ffffff",
            width=5
        )
        self.prop_icon_entry.pack(side=tk.LEFT, padx=(0, 5))
        
        # Selector de iconos
        self.icon_selector = ttk.Combobox(
            icon_frame,
            values=self.config["icons"],
            font=("Arial", 11),
            state="readonly",
            width=10
        )
        self.icon_selector.pack(side=tk.LEFT)
        self.icon_selector.bind('<<ComboboxSelected>>', self.on_icon_select)
        
        # Acción
        tk.Label(
            right_frame,
            text="Acción:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="#ffffff"
        ).pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        self.prop_action_combo = ttk.Combobox(
            right_frame,
            font=("Arial", 11),
            state="readonly"
        )
        self.prop_action_combo.pack(fill=tk.X, padx=10, pady=5)
        
        # Incremento
        tk.Label(
            right_frame,
            text="Incremento por paso:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="#ffffff"
        ).pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        self.prop_increment_entry = tk.Entry(
            right_frame,
            font=("Arial", 12),
            bg="#3d3d3d",
            fg="#ffffff",
            insertbackground="#ffffff"
        )
        self.prop_increment_entry.pack(fill=tk.X, padx=10, pady=5)
        
        # Botón aplicar cambios
        tk.Button(
            right_frame,
            text="✅ APLICAR CAMBIOS",
            font=("Arial", 12, "bold"),
            bg="#4a9d4a",
            fg="#ffffff",
            command=self.apply_property_changes
        ).pack(fill=tk.X, padx=10, pady=20)
        
        # Info de acciones disponibles
        actions_info_frame = tk.LabelFrame(
            right_frame,
            text="📚 ACCIONES DISPONIBLES",
            font=("Arial", 10, "bold"),
            bg="#2d2d2d",
            fg="#ffffff"
        )
        actions_info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        actions_scroll = tk.Scrollbar(actions_info_frame)
        actions_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.actions_text = tk.Text(
            actions_info_frame,
            font=("Consolas", 9),
            bg="#3d3d3d",
            fg="#aaaaaa",
            wrap=tk.WORD,
            yscrollcommand=actions_scroll.set,
            height=10
        )
        self.actions_text.pack(fill=tk.BOTH, expand=True)
        actions_scroll.config(command=self.actions_text.yview)
        
        # Cargar info de acciones
        self.load_actions_info()
        
        # ============ PANEL INFERIOR: Botones de acción ============
        bottom_frame = tk.Frame(self.root, bg="#2d2d2d", height=80)
        bottom_frame.pack(fill=tk.X, padx=10, pady=10)
        bottom_frame.pack_propagate(False)
        
        tk.Button(
            bottom_frame,
            text="💾 GUARDAR CONFIGURACIÓN",
            font=("Arial", 14, "bold"),
            bg="#4a9d4a",
            fg="#ffffff",
            command=self.save_all
        ).pack(side=tk.LEFT, padx=10, pady=10, expand=True, fill=tk.BOTH)
        
        tk.Button(
            bottom_frame,
            text="🔄 RESTAURAR PREDETERMINADOS",
            font=("Arial", 14, "bold"),
            bg="#d9a54a",
            fg="#000000",
            command=self.restore_defaults
        ).pack(side=tk.LEFT, padx=10, pady=10, expand=True, fill=tk.BOTH)
        
        tk.Button(
            bottom_frame,
            text="❌ SALIR",
            font=("Arial", 14, "bold"),
            bg="#d94a4a",
            fg="#ffffff",
            command=self.exit_app
        ).pack(side=tk.LEFT, padx=10, pady=10, expand=True, fill=tk.BOTH)
    
    def load_actions_info(self):
        """Cargar información de acciones disponibles"""
        self.actions_text.delete(1.0, tk.END)
        
        for category, actions in self.config["available_actions"].items():
            self.actions_text.insert(tk.END, f"\n═══ {category.upper()} ═══\n", "category")
            for action_id, description in actions.items():
                self.actions_text.insert(tk.END, f"  • {action_id}\n    → {description}\n\n")
        
        self.actions_text.config(state=tk.DISABLED)
        
        # Actualizar combobox de acciones
        all_actions = []
        for actions in self.config["available_actions"].values():
            all_actions.extend(actions.keys())
        all_actions.insert(0, "null (Sin acción)")
        self.prop_action_combo['values'] = all_actions
    
    def select_set(self, set_id):
        """Seleccionar un SET"""
        self.current_set.set(set_id)
        self.load_set_data()
    
    def load_set_data(self):
        """Cargar datos del SET actual"""
        set_id = self.current_set.get()
        set_data = self.config["tool_sets"][set_id]
        
        # Cargar nombre y color
        self.set_name_entry.delete(0, tk.END)
        self.set_name_entry.insert(0, set_data["name"])
        
        self.color_preview.config(bg=set_data["color"])
        
        # Cargar propiedades
        self.props_listbox.delete(0, tk.END)
        for i, prop in enumerate(set_data["properties"]):
            display = f"{i+1}. {prop['icon']} {prop['name']} → {prop.get('action', 'null')}"
            self.props_listbox.insert(tk.END, display)
        
        # Limpiar editor de propiedad
        self.clear_property_editor()
    
    def on_property_select(self, event):
        """Cuando se selecciona una propiedad"""
        selection = self.props_listbox.curselection()
        if not selection:
            return
        
        self.selected_property_index = selection[0]
        set_id = self.current_set.get()
        prop = self.config["tool_sets"][set_id]["properties"][self.selected_property_index]
        
        # Cargar datos en el editor
        self.prop_name_entry.delete(0, tk.END)
        self.prop_name_entry.insert(0, prop["name"])
        
        self.prop_icon_entry.delete(0, tk.END)
        self.prop_icon_entry.insert(0, prop["icon"])
        
        action = prop.get("action", "null")
        if action is None:
            action = "null"
        self.prop_action_combo.set(action if action != "null" else "null (Sin acción)")
        
        self.prop_increment_entry.delete(0, tk.END)
        self.prop_increment_entry.insert(0, str(prop.get("increment", 1)))
    
    def clear_property_editor(self):
        """Limpiar el editor de propiedades"""
        self.prop_name_entry.delete(0, tk.END)
        self.prop_icon_entry.delete(0, tk.END)
        self.prop_action_combo.set("")
        self.prop_increment_entry.delete(0, tk.END)
        self.selected_property_index = None
    
    def on_icon_select(self, event):
        """Cuando se selecciona un icono del combobox"""
        icon = self.icon_selector.get()
        self.prop_icon_entry.delete(0, tk.END)
        self.prop_icon_entry.insert(0, icon)
    
    def apply_property_changes(self):
        """Aplicar cambios a la propiedad seleccionada"""
        if self.selected_property_index is None:
            messagebox.showwarning("Advertencia", "Selecciona una propiedad primero")
            return
        
        set_id = self.current_set.get()
        prop = self.config["tool_sets"][set_id]["properties"][self.selected_property_index]
        
        # Aplicar cambios
        prop["name"] = self.prop_name_entry.get()
        prop["icon"] = self.prop_icon_entry.get()
        
        action = self.prop_action_combo.get()
        if action.startswith("null"):
            prop["action"] = None
        else:
            prop["action"] = action
        
        try:
            prop["increment"] = int(self.prop_increment_entry.get())
        except ValueError:
            prop["increment"] = 1
        
        # Recargar lista
        self.load_set_data()
        messagebox.showinfo("✅", "Propiedad actualizada")
    
    def add_property(self):
        """Agregar nueva propiedad"""
        set_id = self.current_set.get()
        new_prop = {
            "name": "NUEVA PROPIEDAD",
            "icon": "⚙️",
            "action": None,
            "increment": 1
        }
        self.config["tool_sets"][set_id]["properties"].append(new_prop)
        self.load_set_data()
    
    def delete_property(self):
        """Eliminar propiedad seleccionada"""
        if self.selected_property_index is None:
            messagebox.showwarning("Advertencia", "Selecciona una propiedad primero")
            return
        
        if messagebox.askyesno("Confirmar", "¿Eliminar esta propiedad?"):
            set_id = self.current_set.get()
            del self.config["tool_sets"][set_id]["properties"][self.selected_property_index]
            self.load_set_data()
    
    def move_property_up(self):
        """Mover propiedad hacia arriba"""
        if self.selected_property_index is None or self.selected_property_index == 0:
            return
        
        set_id = self.current_set.get()
        props = self.config["tool_sets"][set_id]["properties"]
        idx = self.selected_property_index
        
        props[idx], props[idx-1] = props[idx-1], props[idx]
        self.load_set_data()
        self.props_listbox.selection_set(idx-1)
        self.selected_property_index = idx-1
    
    def move_property_down(self):
        """Mover propiedad hacia abajo"""
        set_id = self.current_set.get()
        props = self.config["tool_sets"][set_id]["properties"]
        
        if self.selected_property_index is None or self.selected_property_index >= len(props) - 1:
            return
        
        idx = self.selected_property_index
        props[idx], props[idx+1] = props[idx+1], props[idx]
        self.load_set_data()
        self.props_listbox.selection_set(idx+1)
        self.selected_property_index = idx+1
    
    def change_color(self):
        """Cambiar color del SET"""
        set_id = self.current_set.get()
        current_color = self.config["tool_sets"][set_id]["color"]
        
        color = colorchooser.askcolor(title="Seleccionar Color", color=current_color)
        if color[1]:
            self.config["tool_sets"][set_id]["color"] = color[1]
            self.color_preview.config(bg=color[1])
    
    def save_all(self):
        """Guardar todos los cambios"""
        # Guardar nombre del SET actual
        set_id = self.current_set.get()
        self.config["tool_sets"][set_id]["name"] = self.set_name_entry.get()
        
        # Guardar configuración
        if self.save_config():
            messagebox.showinfo("✅", "¡Configuración guardada!\n\nReinicia la aplicación para ver los cambios.")
    
    def restore_defaults(self):
        """Restaurar configuración predeterminada"""
        if messagebox.askyesno(
            "⚠️ Restaurar",
            "¿Restaurar la configuración predeterminada?\n\n"
            "Se creará un backup de la configuración actual."
        ):
            # Aquí puedes copiar el config.json original
            messagebox.showinfo("Info", "Crea una copia de config.json original para restaurar")
    
    def exit_app(self):
        """Salir de la aplicación"""
        if messagebox.askyesno("Salir", "¿Guardar cambios antes de salir?"):
            self.save_all()
        self.root.quit()
    
    def run(self):
        """Ejecutar la aplicación"""
        self.root.mainloop()

if __name__ == "__main__":
    app = ConfigEditor()
    app.run()
