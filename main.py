from servicios.auth_servicio import AuthServicio
from servicios.tarea_servicio import TareaServicio
from ui.login_tkinter import VentanaLogin
from ui.app_tkinter import AppTareas

def iniciar_app():
    servicio = TareaServicio()
    app = AppTareas(servicio)
    app.mainloop()

def main():
    auth = AuthServicio()
    login = VentanaLogin(auth, iniciar_app)
    login.mainloop()

if __name__ == "__main__":
    main()