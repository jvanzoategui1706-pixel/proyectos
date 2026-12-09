from urllib.parse import quote
from flask import Blueprint, render_template, request, redirect, abort
from app.database.db import get_db, SELECT_CLASES
from app.constantes import NIVELES, ZONAS

servicios_bp = Blueprint('servicios', __name__)


@servicios_bp.route('/servicios')
def servicios():
    """Muestra las categorías como tarjetas de colores."""
    db = get_db()

    categorias = db.execute('''
        SELECT cat.*, COUNT(c.id) AS total_clases
        FROM categorias cat
        LEFT JOIN subcategorias s ON s.categoria_id = cat.id
        LEFT JOIN clases c        ON c.subcategoria_id = s.id
        GROUP BY cat.id
        ORDER BY cat.id
    ''').fetchall()

    subcategorias = db.execute(
        'SELECT * FROM subcategorias ORDER BY nombre'
    ).fetchall()

    return render_template('servicios.html', categorias=categorias,
                           subcategorias=subcategorias)


@servicios_bp.route('/servicios/<int:categoria_id>')
def categoria(categoria_id):
    """Clases de una categoría, con filtros por subcategoría, nivel y zona."""
    db = get_db()

    cat = db.execute('SELECT * FROM categorias WHERE id = ?', (categoria_id,)).fetchone()
    if cat is None:
        abort(404)

    subcategorias = db.execute(
        'SELECT * FROM subcategorias WHERE categoria_id = ? ORDER BY nombre',
        (categoria_id,)
    ).fetchall()

    # Filtros que llegan por la URL:  /servicios/1?sub=2&nivel=Primaria&zona=...
    sub = request.args.get('sub', type=int)
    nivel = request.args.get('nivel', '')
    zona = request.args.get('zona', '')

    # Se arma la consulta agregando un AND por cada filtro elegido
    sql = SELECT_CLASES + ' WHERE cat.id = ?'
    parametros = [categoria_id]

    if sub:
        sql += ' AND s.id = ?'
        parametros.append(sub)
    if nivel:
        sql += ' AND c.nivel = ?'
        parametros.append(nivel)
    if zona:
        sql += ' AND c.zona = ?'
        parametros.append(zona)

    sql += ' ORDER BY c.fecha_publicacion DESC, c.id DESC'
    clases = db.execute(sql, parametros).fetchall()

    return render_template('categoria.html', cat=cat, subcategorias=subcategorias,
                           clases=clases, niveles=NIVELES, zonas=ZONAS,
                           sub=sub, nivel=nivel, zona=zona,
                           color_nav=cat['color'])


@servicios_bp.route('/whatsapp/<int:clase_id>')
def whatsapp(clase_id):
    """Cuenta el clic y redirige al WhatsApp del profesor con un mensaje listo."""
    db = get_db()

    clase = db.execute(SELECT_CLASES + ' WHERE c.id = ?', (clase_id,)).fetchone()
    if clase is None:
        abort(404)

    db.execute('UPDATE clases SET clics_whatsapp = clics_whatsapp + 1 WHERE id = ?',
               (clase_id,))
    db.commit()

    mensaje = (f"Hola {clase['profesor']}, vi tu clase de {clase['materia']} "
               f"({clase['nivel']}) en Nexora y quisiera más información.")

    return redirect(f"https://wa.me/591{clase['whatsapp']}?text={quote(mensaje)}")
