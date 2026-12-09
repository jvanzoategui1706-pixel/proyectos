from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.database.db import get_db
from app.constantes import MOTIVOS_CONTACTO

contact_bp = Blueprint('contact', __name__)


@contact_bp.route('/contacto', methods=['GET', 'POST'])
def contacto():
    """Formulario para escribir al equipo de Nexora (no a un profesor)."""
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        email = request.form.get('email', '').strip()
        telefono = request.form.get('telefono', '').strip()
        motivo = request.form.get('motivo', '')
        mensaje = request.form.get('mensaje', '').strip()

        # Validación en el servidor (por si alguien salta la validación HTML5)
        if not nombre or not email or not telefono or not mensaje:
            flash('Por favor completa todos los campos.', 'danger')
        elif motivo not in MOTIVOS_CONTACTO:
            flash('Elige un motivo de la lista.', 'danger')
        else:
            db = get_db()
            db.execute(
                'INSERT INTO contactos (nombre, email, telefono, motivo, mensaje) '
                'VALUES (?, ?, ?, ?, ?)',
                (nombre, email, telefono, motivo, mensaje)
            )
            db.commit()
            flash('¡Gracias! Recibimos tu mensaje y te responderemos pronto.', 'success')
            return redirect(url_for('contact.contacto'))

    return render_template('contacto.html', motivos=MOTIVOS_CONTACTO)
