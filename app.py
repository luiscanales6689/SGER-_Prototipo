from flask import Flask, render_template, request, redirect, url_for, session
from models.evento import Evento
from models.reserva import Reserva
from models.usuario import Usuario

# ============================================
# CONFIGURACIÓN DE LA APLICACIÓN
# ============================================

app = Flask(__name__)
app.secret_key = 'clave_secreta_sger_2025'  # Clave para sesiones (simulación de seguridad)

# ============================================
# DATOS SIMULADOS EN MEMORIA (Mock Data)
# ============================================

# Eventos disponibles (Iteración 1)
eventos = [
    Evento(1, "Conferencia Anual 2024", "2025-01-15", 50),
    Evento(2, "Seminario de Tecnología", "2025-02-10", 30),
    Evento(3, "Taller de Desarrollo Web", "2025-02-28", 25),
    Evento(4, "Networking Profesional", "2025-03-15", 0), # Evento agotado para simulación
]

# Reservas simuladas (Iteración 2)
reservas_simuladas = []

# Usuarios simulados (Iteración 3)
usuarios_simulados = {
    "admin": Usuario("admin", "admin"),
    "cliente": Usuario("cliente", "cliente")
}

# ============================================
# RUTAS PRINCIPALES
# ============================================

@app.route("/")
def index():
    """Página de inicio - Redirige a eventos."""
    return redirect(url_for('listar_eventos'))


@app.route("/eventos")
def listar_eventos():
    """
    Iteración 1: Visualización de Eventos
    Muestra un listado de todos los eventos disponibles.
    """
    return render_template("eventos.html", eventos=eventos)


@app.route("/evento/<int:evento_id>")
def evento_detalle(evento_id):
    """
    Página de detalle de un evento específico.
    """
    evento = next((e for e in eventos if e.id == evento_id), None)
    
    if not evento:
        return "Evento no encontrado", 404
    
    return render_template("evento_detalle.html", evento=evento)


# ============================================
# RUTAS DE RESERVA (Iteración 2)
# ============================================

@app.route("/reservar/<int:evento_id>", methods=["GET", "POST"])
def reservar_evento(evento_id):
    """
    Maneja la visualización del formulario y el procesamiento de la reserva.
    """
    evento = next((e for e in eventos if e.id == evento_id), None)

    if not evento:
        return "Evento no encontrado", 404

    if request.method == "POST":
        nombre_usuario = request.form.get("nombre_usuario")
        asistentes = int(request.form.get("asistentes", 1))
        
        if evento.cupos >= asistentes:
            evento.cupos -= asistentes
            nueva_reserva = Reserva(evento_id, nombre_usuario)
            reservas_simuladas.append(nueva_reserva)
            
            return render_template(
                "reserva_resultado.html", 
                evento=evento, 
                mensaje="¡Reserva exitosa!", 
                exito=True
            )
        else:
            mensaje = f"Lo sentimos, no hay suficientes cupos disponibles. Disponibles: {evento.cupos}"
            return render_template(
                "reserva_resultado.html", 
                evento=evento, 
                mensaje=mensaje, 
                exito=False
            )

    return render_template("reserva_form.html", evento=evento)


# ============================================
# RUTAS DE AUTENTICACIÓN (Iteración 3)
# ============================================

@app.route("/login", methods=["GET", "POST"])
def login():
    """
    Iteración 3: Simulación de Login
    """
    if request.method == "POST":
        username = request.form.get("username")
        
        if username in usuarios_simulados:
            session['username'] = username
            session['rol'] = usuarios_simulados[username].rol
            
            return redirect(url_for('listar_eventos'))
        else:
            return render_template(
                "login.html", 
                error="Usuario no encontrado. Intenta con 'admin' o 'cliente'."
            )
    
    return render_template("login.html")


@app.route("/logout")
def logout():
    """Cierre de sesión."""
    session.pop('username', None)
    session.pop('rol', None)
    return redirect(url_for('listar_eventos'))


@app.route("/cancelar_reserva/<int:reserva_id>")
def cancelar_reserva(reserva_id):
    """
    Iteración 3: Simulación de Cancelación
    """
    if 'rol' not in session or session['rol'] != 'cliente':
        return "Acceso denegado. Solo clientes pueden cancelar.", 403
    
    mensaje = f"Simulación: La reserva {reserva_id} ha sido cancelada exitosamente."
    return render_template(
        "reserva_resultado.html", 
        mensaje=mensaje, 
        exito=True,
        evento=None
    )


# ============================================
# PUNTO DE ENTRADA
# ============================================

if __name__ == "__main__":
    app.run(debug=True)