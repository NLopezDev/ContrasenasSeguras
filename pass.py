import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip


class GeneradorContraseñas:
    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Contraseñas Seguras")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        # Variables
        self.longitud_var = tk.IntVar(value=12)
        self.mayusculas_var = tk.BooleanVar(value=True)
        self.minusculas_var = tk.BooleanVar(value=True)
        self.numeros_var = tk.BooleanVar(value=True)
        self.simbolos_var = tk.BooleanVar(value=True)
        self.contraseña_var = tk.StringVar()

        # Estilo
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#f0f0f0')
        self.style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        self.style.configure('TButton', font=('Arial', 10))

        self.crear_interfaz()

    def crear_interfaz(self):
        # Marco principal
        main_frame = ttk.Frame(self.root)
        main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        # Título
        title_label = ttk.Label(main_frame,
                                text="Generador de Contraseñas Seguras",
                                font=('Arial', 14, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Configuración de longitud
        length_frame = ttk.Frame(main_frame)
        length_frame.grid(row=1, column=0, columnspan=2, pady=5, sticky=tk.W)

        ttk.Label(length_frame, text="Longitud de la contraseña:").pack(side=tk.LEFT)
        length_spin = ttk.Spinbox(length_frame, from_=8, to=50, width=5,
                                  textvariable=self.longitud_var)
        length_spin.pack(side=tk.LEFT, padx=5)

        # Opciones de caracteres
        options_frame = ttk.Frame(main_frame)
        options_frame.grid(row=2, column=0, columnspan=2, pady=10, sticky=tk.W)

        ttk.Checkbutton(options_frame, text="Incluir mayúsculas",
                        variable=self.mayusculas_var).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(options_frame, text="Incluir minúsculas",
                        variable=self.minusculas_var).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(options_frame, text="Incluir números",
                        variable=self.numeros_var).grid(row=0, column=1, sticky=tk.W, padx=10)
        ttk.Checkbutton(options_frame, text="Incluir símbolos",
                        variable=self.simbolos_var).grid(row=1, column=1, sticky=tk.W, padx=10)

        # Botón de generación
        generate_btn = ttk.Button(main_frame, text="Generar Contraseña",
                                  command=self.generar_contraseña)
        generate_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # Contraseña generada
        password_frame = ttk.Frame(main_frame)
        password_frame.grid(row=4, column=0, columnspan=2, pady=10, sticky=tk.EW)

        self.password_entry = ttk.Entry(password_frame, textvariable=self.contraseña_var,
                                        font=('Arial', 12), state='readonly', width=30)
        self.password_entry.pack(side=tk.LEFT, padx=5)

        copy_btn = ttk.Button(password_frame, text="Copiar", width=6,
                              command=self.copiar_portapapeles)
        copy_btn.pack(side=tk.LEFT)

        # Fuerza de la contraseña
        self.strength_label = ttk.Label(main_frame, text="", font=('Arial', 10))
        self.strength_label.grid(row=5, column=0, columnspan=2, pady=5)

        # Footer
        footer_label = ttk.Label(main_frame,
                                 text="© 2025 Generador de Contraseñas - NLDev",
                                 font=('Arial', 8))
        footer_label.grid(row=6, column=0, columnspan=2, pady=10)

    def generar_contraseña(self):
        # Verificar al menos un conjunto de caracteres seleccionado
        if not (self.mayusculas_var.get() or self.minusculas_var.get() or
                self.numeros_var.get() or self.simbolos_var.get()):
            messagebox.showerror("Error", "Debes seleccionar al menos un tipo de caracter")
            return

        caracteres = ""
        if self.mayusculas_var.get():
            caracteres += string.ascii_uppercase
        if self.minusculas_var.get():
            caracteres += string.ascii_lowercase
        if self.numeros_var.get():
            caracteres += string.digits
        if self.simbolos_var.get():
            caracteres += string.punctuation

        longitud = self.longitud_var.get()
        contraseña = ''.join(random.choice(caracteres) for _ in range(longitud))
        self.contraseña_var.set(contraseña)

        # Calcular y mostrar fuerza de la contraseña
        self.calcular_fuerza(contraseña)

    def calcular_fuerza(self, contraseña):
        longitud = len(contraseña)
        diversidad = sum([
            1 if any(c in string.ascii_lowercase for c in contraseña) else 0,
            1 if any(c in string.ascii_uppercase for c in contraseña) else 0,
            1 if any(c in string.digits for c in contraseña) else 0,
            1 if any(c in string.punctuation for c in contraseña) else 0
        ])

        puntaje = longitud * diversidad

        if puntaje < 30:
            nivel = "Débil"
            color = "red"
        elif puntaje < 60:
            nivel = "Moderada"
            color = "orange"
        elif puntaje < 90:
            nivel = "Fuerte"
            color = "#9AE630"
        else:
            nivel = "Muy Fuerte"
            color = "#016630"

        self.strength_label.config(text=f"Fuerza: {nivel}", foreground=color)

    def copiar_portapapeles(self):
        contraseña = self.contraseña_var.get()
        if contraseña:
            pyperclip.copy(contraseña)
            messagebox.showinfo("Copiado", "La contraseña ha sido copiada al portapapeles")
        else:
            messagebox.showwarning("Advertencia", "No hay contraseña para copiar")

if __name__ == "__main__":
    root = tk.Tk()
    app = GeneradorContraseñas(root)
    root.mainloop()
