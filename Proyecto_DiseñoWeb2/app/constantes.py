"""Listas fijas que usan los formularios y los filtros.

Son cortas y casi no cambian, por eso no se guardan en tablas.
Las categorías y subcategorías SÍ están en la base de datos (schema.sql).
"""

NIVELES = ['Primaria', 'Secundaria', 'Todos los niveles']

ZONAS = [
    'La Luján (Av. Virgen de Luján)',
    'El Dorado Norte',
    'El Bateón',
    'Magisterio Santa María',
    'Zona Norte (Carretera Norte)',
    'Otra zona',
]

MOTIVOS_CONTACTO = [
    'Quiero publicar mis clases',
    'Tengo un problema con mi cuenta',
    'Reportar una publicación',
    'Otro',
]
