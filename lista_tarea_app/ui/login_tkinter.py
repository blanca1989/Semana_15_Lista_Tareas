import tkinter as tk
from tkinter import messagebox


class VentanaLogin(tk.Tk):
    def __init__(self, auth_servicio, on_success):
        super().__init__()
        self.auth_servicio = auth_servicio
        self.on_success = on_success

        self.title("Inicio de Sesión")
        self.geometry("205x150")  # 🔄 cambiado
        self.eval('tk::PlaceWindow . center')
        self._configurar_ui()

    def _configurar_ui(self):
        # 🔄 cambiado (antes: pady=(20, 5))
        tk.Label(self, text="Usuario:").pack(pady=3.8)
        self.ent_user = tk.Entry(self)
        self.ent_user.pack()

        tk.Label(self, text="Contraseña:").pack(pady=5)
        self.ent_pass = tk.Entry(self, show="*")
        self.ent_pass.pack()

        tk.Button(self, text="Ingresar", command=self._validar_login).pack(pady=20)

    def _validar_login(self):
        usuario = self.ent_user.get()
        password = self.ent_pass.get()

        if self.auth_servicio.validar_credenciales(usuario, password):
            self.destroy()
            self.on_success()
        else:
            messagebox.showerror("Error", "Credenciales incorrectas")