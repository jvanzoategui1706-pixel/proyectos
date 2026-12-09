# Nexora · Apoyo escolar en La Luján

Proyecto formativo de **Diseño Web I (SIS-0140)** – UPDS, Santa Cruz de la Sierra.

Nexora es un directorio web responsive donde **profesores y centros de apoyo escolar** de La Luján y alrededores publican sus clases, y los **padres de familia** las encuentran por categoría y contactan al profesor por **WhatsApp**, sin registrarse.

## Tecnologías

- HTML5 semántico + CSS3 (archivo externo `app/static/css/styles.css`)
- Bootstrap 5.3 y Bootstrap Icons (CDN)
- JavaScript básico (solo modo claro/oscuro: `app/static/js/main.js`)
- Python + Flask (rutas y plantillas Jinja)
- SQLite con **SQL puro** (sin ORM)

## Cómo correrlo

Ver `pasos.txt`. En resumen:

```bash
pip install -r requirements.txt
flask --app run init-db
python run.py
```

Profesor de prueba: `maria@nexora.bo` / `nexora123`

## Estructura

```
run.py              -> arranca el sitio
config.py           -> configuración y datos de contacto de Nexora
app/
  __init__.py       -> crea la app y registra los controladores
  constantes.py     -> listas fijas: niveles, zonas, motivos de contacto
  controllers/
    main_controller.py       -> Inicio y Nosotros
    servicios_controller.py  -> Servicios, categorías, filtros y clic de WhatsApp
    contact_controller.py    -> Contacto con Nexora
    profesor_controller.py   -> registro, login, panel y CRUD de clases
  database/
    db.py           -> conexión a SQLite y comando init-db
    schema.sql      -> tablas y datos de ejemplo
  templates/        -> base.html (diseño común) + una plantilla por página
  static/           -> css, js e imágenes
```

## Base de datos (5 tablas)

`categorias` → `subcategorias` → `clases` ← `profesores` · `contactos`

Cada categoría tiene un **color de Bootstrap** (primary, success, info…) que se usa en las tarjetas, la franja de la categoría y el borde inferior del menú.

## Métrica principal

Cada botón de WhatsApp pasa por `/whatsapp/<id>`, que suma 1 a `clases.clics_whatsapp` antes de abrir WhatsApp. El profesor ve sus clics en su panel.
