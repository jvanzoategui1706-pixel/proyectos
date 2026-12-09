import os
import time
from flask import (Blueprint, render_template, request, redirect, url_for,
                   flash, session, current_app)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from app.database.db import get_db, SELECT_CLASES
from app.constantes import NIVELES, ZONAS

profesor_bp = Blueprint('profesor', __name__, url_prefix='/profesor')

EXTENSIONES_FOTO = ('png', 'jpg', 'jpeg', 'webp')


# ---------------------------------------------------------------------
# Registro, inicio y cierre de sesión
# ---------------------------------------------------------------------

@profesor_bp.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        email = request.form.get('email', '').strip().lower()
        whatsapp = request.form.get('whatsapp', '').strip()
        bio = request.form.get('bio', '').strip()
        password = request.form.get('password', '')
        confirmar = request.form.get('confirmar', '')

        # Validaciones del servidor
        if not nombre or not email or not password:
            flash('Completa todos los campos obligatorios.', 'danger')
        elif not (whatsapp.isdigit() and len(whatsapp) == 8):
            flash('El WhatsApp debe tener 8 dígitos, por ejemplo 71234567.', 'danger')
        elif len(password) < 6:
            flash('La contraseña debe tener al menos 6 caracteres.', 'danger')
        elif password != confirmar:
            flash('Las contraseñas no coinciden.', 'danger')
        else:
            foto = guardar_foto(request.files.get('foto'))
            db = get_db()
            try:
                cursor = db.execute(
                    'INSERT INTO profesores (nombre, email, password_hash, whatsapp, bio, foto) '
                    'VALUES (?, ?, ?, ?, ?, ?)',
                    (nombre, email, generate_password_hash(password), whatsapp, bio, foto)
                )
                db.commit()
            except db.IntegrityError:
                flash('Ese correo ya está registrado. Inicia sesión.', 'danger')
            else:
                # Queda con la sesión iniciada después de registrarse
                session['profesor_id'] = cursor.lastrowid
                session['profesor_nombre'] = nombre
                flash('¡Bienvenido a Nexora! Ya puedes publicar tu primera clase.', 'success')
                return redirect(url_for('profesor.panel'))

    return render_template('profesor/registro.html')


@profesor_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        db = get_db()
        profesor = db.execute('SELECT * FROM profesores WHERE email = ?', (email,)).fetchone()

        if profesor is None or not check_password_hash(profesor['password_hash'], password):
            flash('Correo o contraseña incorrectos.', 'danger')
        else:
            session['profesor_id'] = profesor['id']
            session['profesor_nombre'] = profesor['nombre']
            return redirect(url_for('profesor.panel'))

    return render_template('profesor/login.html')


@profesor_bp.route('/logout')
def logout():
    session.clear()
    flash('Cerraste sesión.', 'info')
    return redirect(url_for('main.index'))


# ---------------------------------------------------------------------
# Panel del profesor: ver, crear, editar y eliminar sus clases
# ---------------------------------------------------------------------

@profesor_bp.route('/panel')
def panel():
    if 'profesor_id' not in session:
        flash('Inicia sesión para entrar a tu panel.', 'warning')
        return redirect(url_for('profesor.login'))

    db = get_db()
    clases = db.execute(
        SELECT_CLASES + ' WHERE c.profesor_id = ? ORDER BY c.id DESC',
        (session['profesor_id'],)
    ).fetchall()

    return render_template('profesor/panel.html', clases=clases)


@profesor_bp.route('/clase/nueva', methods=['GET', 'POST'])
def nueva_clase():
    if 'profesor_id' not in session:
        flash('Inicia sesión para publicar una clase.', 'warning')
        return redirect(url_for('profesor.login'))

    if request.method == 'POST':
        datos, error = leer_formulario_clase()
        if error:
            flash(error, 'danger')
        else:
            db = get_db()
            db.execute(
                'INSERT INTO clases (profesor_id, subcategoria_id, nivel, zona, horario, '
                'precio, descripcion, logros) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                (session['profesor_id'],) + datos
            )
            db.commit()
            flash('¡Clase publicada! Ya aparece en Servicios.', 'success')
            return redirect(url_for('profesor.panel'))

    return render_template('profesor/form_clase.html', clase=None,
                           subcategorias=listar_subcategorias(),
                           niveles=NIVELES, zonas=ZONAS)


@profesor_bp.route('/clase/<int:clase_id>/editar', methods=['GET', 'POST'])
def editar_clase(clase_id):
    if 'profesor_id' not in session:
        flash('Inicia sesión para editar tus clases.', 'warning')
        return redirect(url_for('profesor.login'))

    db = get_db()
    # "AND profesor_id = ?" evita que un profesor edite clases de otro
    clase = db.execute('SELECT * FROM clases WHERE id = ? AND profesor_id = ?',
                       (clase_id, session['profesor_id'])).fetchone()
    if clase is None:
        flash('No encontramos esa clase.', 'danger')
        return redirect(url_for('profesor.panel'))

    if request.method == 'POST':
        datos, error = leer_formulario_clase()
        if error:
            flash(error, 'danger')
        else:
            db.execute(
                'UPDATE clases SET subcategoria_id = ?, nivel = ?, zona = ?, horario = ?, '
                'precio = ?, descripcion = ?, logros = ? '
                'WHERE id = ? AND profesor_id = ?',
                datos + (clase_id, session['profesor_id'])
            )
            db.commit()
            flash('Clase actualizada.', 'success')
            return redirect(url_for('profesor.panel'))

    return render_template('profesor/form_clase.html', clase=clase,
                           subcategorias=listar_subcategorias(),
                           niveles=NIVELES, zonas=ZONAS)


@profesor_bp.route('/clase/<int:clase_id>/eliminar', methods=['POST'])
def eliminar_clase(clase_id):
    if 'profesor_id' not in session:
        return redirect(url_for('profesor.login'))

    db = get_db()
    db.execute('DELETE FROM clases WHERE id = ? AND profesor_id = ?',
               (clase_id, session['profesor_id']))
    db.commit()
    flash('Clase eliminada.', 'info')
    return redirect(url_for('profesor.panel'))


# ---------------------------------------------------------------------
# Funciones de apoyo
# ---------------------------------------------------------------------

def leer_formulario_clase():
    """Lee el formulario de clase. Devuelve (datos, error)."""
    subcategoria_id = request.form.get('subcategoria_id', type=int)
    nivel = request.form.get('nivel', '')
    zona = request.form.get('zona', '')
    horario = request.form.get('horario', '').strip()
    precio = request.form.get('precio', type=float)
    descripcion = request.form.get('descripcion', '').strip()
    logros = request.form.get('logros', '').strip() or None

    if not subcategoria_id or not horario or not descripcion:
        return None, 'Completa todos los campos obligatorios.'
    if nivel not in NIVELES or zona not in ZONAS:
        return None, 'Elige un nivel y una zona de la lista.'
    if precio is None or precio < 0:
        return None, 'Escribe un precio válido.'

    return (subcategoria_id, nivel, zona, horario, precio, descripcion, logros), None


def listar_subcategorias():
    """Subcategorías con el nombre de su categoría (para el <select> con <optgroup>)."""
    return get_db().execute('''
        SELECT s.id, s.nombre, cat.nombre AS categoria
        FROM subcategorias s
        JOIN categorias cat ON cat.id = s.categoria_id
        ORDER BY cat.id, s.nombre
    ''').fetchall()


def guardar_foto(archivo):
    """Guarda la foto subida y devuelve su nombre. Sin foto -> 'default.svg'."""
    if not archivo or archivo.filename == '':
        return 'default.svg'

    extension = archivo.filename.rsplit('.', 1)[-1].lower()
    if extension not in EXTENSIONES_FOTO:
        return 'default.svg'

    # Se agrega la hora al nombre para que dos fotos no se pisen
    nombre = f'{int(time.time())}_{secure_filename(archivo.filename)}'
    os.makedirs(current_app.config['CARPETA_FOTOS'], exist_ok=True)
    archivo.save(os.path.join(current_app.config['CARPETA_FOTOS'], nombre))
    return nombre
