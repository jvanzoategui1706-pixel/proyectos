from flask import Blueprint, render_template
from app.database.db import get_db, SELECT_CLASES

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    db = get_db()

    # Categorías con la cantidad de clases que tiene cada una
    categorias = db.execute('''
        SELECT cat.*, COUNT(c.id) AS total_clases
        FROM categorias cat
        LEFT JOIN subcategorias s ON s.categoria_id = cat.id
        LEFT JOIN clases c        ON c.subcategoria_id = s.id
        GROUP BY cat.id
        ORDER BY cat.id
    ''').fetchall()

    # Las 3 clases con más clics en WhatsApp
    populares = db.execute(
        SELECT_CLASES + ' ORDER BY c.clics_whatsapp DESC, c.id DESC LIMIT 3'
    ).fetchall()

    return render_template('index.html', categorias=categorias, populares=populares)


@main_bp.route('/nosotros')
def nosotros():
    db = get_db()

    # Equipo docente = profesores registrados, con su número de clases
    profesores = db.execute('''
        SELECT p.*, COUNT(c.id) AS total_clases
        FROM profesores p
        LEFT JOIN clases c ON c.profesor_id = p.id
        GROUP BY p.id
        ORDER BY p.nombre
    ''').fetchall()

    return render_template('nosotros.html', profesores=profesores)
