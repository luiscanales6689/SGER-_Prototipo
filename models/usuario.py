# models/usuario.py

class Usuario:
    """Representa un usuario con un rol en el sistema."""
    def __init__(self, username, rol):
        self.username = username
        self.rol = rol # 'admin' o 'cliente'