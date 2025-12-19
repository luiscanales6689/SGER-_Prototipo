# models/reserva.py

class Reserva:
    """Representa una reserva en el sistema."""
    def __init__(self, evento_id, nombre_usuario):
        self.evento_id = evento_id
        self.nombre_usuario = nombre_usuario