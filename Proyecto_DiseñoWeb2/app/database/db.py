import sqlite3
import click
from flask import current_app, g


# Consulta base para listar clases con su materia, categoría (color) y profesor.
# Se reutiliza en varios controladores agregándole WHERE / ORDER BY al final.
SELECT_CLASES = '''
    SELECT c.*,
           s.nombre   AS materia,
           cat.id     AS categoria_id,
           cat.nombre AS categoria,
           cat.color  AS color,
           cat.icono  AS icono,
           p.nombre   AS profesor,
           p.foto     AS foto,
           p.bio      AS bio,
           p.whatsapp AS whatsapp
    FROM clases c
    JOIN subcategorias s ON s.id = c.subcategoria_id
    JOIN categorias cat  ON cat.id = s.categoria_id
    JOIN profesores p    ON p.id = c.profesor_id
'''


def get_db():
    """Abre una conexión a SQLite (una por petición) y la reutiliza."""
    if 'db' not in g:
        g.db = sqlite3.connect(current_app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row            # filas como diccionario: fila['nombre']
        g.db.execute('PRAGMA foreign_keys = ON')  # SQLite trae las FK apagadas
    return g.db


def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    with current_app.open_resource('database/schema.sql') as f:
        db.executescript(f.read().decode('utf8'))


@click.command('init-db')
def init_db_command():
    """Crea las tablas y carga los datos de ejemplo desde schema.sql."""
    init_db()
    click.echo('Base de datos de Nexora creada con éxito.')


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
