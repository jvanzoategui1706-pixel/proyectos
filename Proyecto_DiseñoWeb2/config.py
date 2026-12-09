import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Clave para firmar la sesión (login). Cambiarla si se publica el sitio.
    SECRET_KEY = 'nexora-clave-universitaria-cambiar-en-produccion'

    # Archivo de la base de datos SQLite
    DATABASE = os.path.join(BASE_DIR, 'nexora.db')

    # Carpeta donde se guardan las fotos de los profesores
    CARPETA_FOTOS = os.path.join(BASE_DIR, 'app', 'static', 'img', 'profesores')

    # Tamaño máximo de archivo subido: 2 MB
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024

    # Datos de contacto de Nexora (se muestran en el pie y en Contacto).
    # Reemplazar por los datos reales del equipo.
    NEXORA = {
        'direccion': 'Av. Virgen de Luján, entre 6to y 7mo anillo, Santa Cruz de la Sierra',
        'email': 'contacto@nexora.bo',
        'telefono': '70000000',
        'horario': 'Lunes a sábado, 8:00 a 20:00',
        'facebook': '#',
        'instagram': '#',
        'tiktok': '#',
    }
