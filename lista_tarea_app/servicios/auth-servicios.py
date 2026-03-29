class AuthServicio:

    def validar_credenciales(self, usuario: str, password: str) -> bool:
        return usuario == "admin" and password == "1345"