# models/evento.py

class Evento:
    """Representa un evento en el sistema."""
    def __init__(self, id, nombre, fecha, cupos):
        self.id = id
        self.nombre = nombre
        self.fecha = fecha
        self.cupos = cupos