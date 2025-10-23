import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
from pathlib import Path


class TextReplacerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Reemplazador de Texto en Archivos")
        self.root.geometry("800x600")
        self.root.resizable(True, True)

        # Variables
        self.directory_path = tk.StringVar()
        self.search_text = tk.StringVar()
        self.replace_text = tk.StringVar()
        self.file_extensions = tk.StringVar(value="*")  # Por defecto todos los archivos
        self.case_sensitive = tk.BooleanVar(value=True)

        self.create_widgets()

    def create_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configurar peso de filas y columnas
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Directorio raíz
        ttk.Label(main_frame, text="Directorio raíz:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.directory_path, width=50).grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        ttk.Button(main_frame, text="Examinar...", command=self.browse_directory).grid(row=0, column=2, pady=5)

        # Texto a buscar
        ttk.Label(main_frame, text="Texto a buscar:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.search_text, width=50).grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=5, columnspan=2)

        # Texto de reemplazo
        ttk.Label(main_frame, text="Reemplazar con:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.replace_text, width=50).grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=5, columnspan=2)

        # Extensiones de archivo
        ttk.Label(main_frame, text="Extensiones:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ext_frame = ttk.Frame(main_frame)
        ext_frame.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=5, columnspan=2)
        ttk.Entry(ext_frame, textvariable=self.file_extensions, width=30).pack(side=tk.LEFT)
        ttk.Label(ext_frame, text="  (ej: *.php, *.txt o * para todos)", font=('Arial', 8)).pack(side=tk.LEFT)

        # Opciones
        options_frame = ttk.Frame(main_frame)
        options_frame.grid(row=4, column=0, columnspan=3, sticky=tk.W, pady=10)
        ttk.Checkbutton(options_frame, text="Sensible a mayúsculas/minúsculas",
                       variable=self.case_sensitive).pack(side=tk.LEFT)

        # Botones de acción
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=10)

        ttk.Button(button_frame, text="Vista Previa", command=self.preview_changes,
                  style="Accent.TButton").pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Reemplazar", command=self.replace_text_action,
                  style="Accent.TButton").pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Limpiar", command=self.clear_log).pack(side=tk.LEFT, padx=5)

        # Área de log
        ttk.Label(main_frame, text="Registro de operaciones:").grid(row=6, column=0, sticky=tk.W, pady=(10, 5))

        log_frame = ttk.Frame(main_frame)
        log_frame.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        main_frame.rowconfigure(7, weight=1)

        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80, wrap=tk.WORD)
        self.log_text.pack(fill=tk.BOTH, expand=True)

        # Barra de estado
        self.status_label = ttk.Label(main_frame, text="Listo", relief=tk.SUNKEN)
        self.status_label.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))

    def browse_directory(self):
        directory = filedialog.askdirectory(title="Seleccionar directorio raíz")
        if directory:
            self.directory_path.set(directory)
            self.log(f"Directorio seleccionado: {directory}")

    def log(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()

    def clear_log(self):
        self.log_text.delete(1.0, tk.END)
        self.status_label.config(text="Listo")

    def validate_inputs(self):
        if not self.directory_path.get():
            messagebox.showerror("Error", "Por favor selecciona un directorio raíz")
            return False

        if not os.path.isdir(self.directory_path.get()):
            messagebox.showerror("Error", "El directorio especificado no existe")
            return False

        if not self.search_text.get():
            messagebox.showerror("Error", "Por favor ingresa el texto a buscar")
            return False

        return True

    def get_files_to_process(self):
        directory = self.directory_path.get()
        extensions = self.file_extensions.get().strip()

        files_to_process = []

        if extensions == "*" or extensions == "":
            # Procesar todos los archivos
            for root, dirs, files in os.walk(directory):
                for file in files:
                    files_to_process.append(os.path.join(root, file))
        else:
            # Procesar solo archivos con extensiones específicas
            ext_list = [ext.strip().replace("*", "") for ext in extensions.split(",")]
            for root, dirs, files in os.walk(directory):
                for file in files:
                    if any(file.endswith(ext) for ext in ext_list):
                        files_to_process.append(os.path.join(root, file))

        return files_to_process

    def preview_changes(self):
        if not self.validate_inputs():
            return

        self.clear_log()
        self.log("=== VISTA PREVIA DE CAMBIOS ===\n")

        search = self.search_text.get()
        files = self.get_files_to_process()
        total_matches = 0
        files_with_matches = 0

        self.status_label.config(text="Analizando archivos...")

        for file_path in files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()

                if self.case_sensitive.get():
                    count = content.count(search)
                else:
                    count = content.lower().count(search.lower())

                if count > 0:
                    files_with_matches += 1
                    total_matches += count
                    self.log(f"✓ {file_path}")
                    self.log(f"  → {count} coincidencia(s) encontrada(s)\n")

            except Exception as e:
                self.log(f"✗ Error al leer {file_path}: {str(e)}\n")

        self.log(f"\n{'='*50}")
        self.log(f"Resumen:")
        self.log(f"  - Archivos analizados: {len(files)}")
        self.log(f"  - Archivos con coincidencias: {files_with_matches}")
        self.log(f"  - Total de coincidencias: {total_matches}")
        self.log(f"{'='*50}")

        self.status_label.config(text=f"Vista previa completada: {total_matches} coincidencias en {files_with_matches} archivos")

    def replace_text_action(self):
        if not self.validate_inputs():
            return

        search = self.search_text.get()
        replace = self.replace_text.get()

        # Confirmar acción
        result = messagebox.askyesno(
            "Confirmar reemplazo",
            f"¿Estás seguro de reemplazar todas las ocurrencias de:\n\n'{search}'\n\npor:\n\n'{replace}'?\n\nEsta acción NO se puede deshacer."
        )

        if not result:
            return

        self.clear_log()
        self.log("=== INICIANDO REEMPLAZO ===\n")

        files = self.get_files_to_process()
        total_replacements = 0
        files_modified = 0

        self.status_label.config(text="Reemplazando texto...")

        for file_path in files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()

                # Realizar el reemplazo
                if self.case_sensitive.get():
                    new_content = content.replace(search, replace)
                    count = content.count(search)
                else:
                    # Reemplazo insensible a mayúsculas (más complejo)
                    import re
                    pattern = re.compile(re.escape(search), re.IGNORECASE)
                    new_content = pattern.sub(replace, content)
                    count = len(pattern.findall(content))

                if new_content != content:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)

                    files_modified += 1
                    total_replacements += count
                    self.log(f"✓ {file_path}")
                    self.log(f"  → {count} reemplazo(s) realizado(s)\n")

            except Exception as e:
                self.log(f"✗ Error al procesar {file_path}: {str(e)}\n")

        self.log(f"\n{'='*50}")
        self.log(f"Resumen:")
        self.log(f"  - Archivos procesados: {len(files)}")
        self.log(f"  - Archivos modificados: {files_modified}")
        self.log(f"  - Total de reemplazos: {total_replacements}")
        self.log(f"{'='*50}")

        self.status_label.config(text=f"Completado: {total_replacements} reemplazos en {files_modified} archivos")
        messagebox.showinfo("Completado", f"Se realizaron {total_replacements} reemplazos en {files_modified} archivos.")


def main():
    root = tk.Tk()
    app = TextReplacerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
