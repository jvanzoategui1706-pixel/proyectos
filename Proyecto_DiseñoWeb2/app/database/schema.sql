-- =====================================================================
-- NEXORA - Base de datos (SQLite)
-- Se ejecuta con:  flask --app run init-db
-- ¡Borra las tablas y las vuelve a crear con los datos de ejemplo!
-- =====================================================================

DROP TABLE IF EXISTS contactos;
DROP TABLE IF EXISTS clases;
DROP TABLE IF EXISTS profesores;
DROP TABLE IF EXISTS subcategorias;
DROP TABLE IF EXISTS categorias;

-- Grandes grupos de servicios. "color" es un color de Bootstrap
-- (primary, success, info, warning, danger, dark, secondary)
-- e "icono" es el nombre de un Bootstrap Icon.
CREATE TABLE categorias (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre      TEXT NOT NULL,
    color       TEXT NOT NULL,
    icono       TEXT NOT NULL,
    descripcion TEXT NOT NULL
);

-- Materias dentro de cada categoría
CREATE TABLE subcategorias (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria_id INTEGER NOT NULL REFERENCES categorias(id),
    nombre       TEXT NOT NULL
);

-- Profesores o centros que publican clases (son los únicos que inician sesión)
CREATE TABLE profesores (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre         TEXT NOT NULL,
    email          TEXT NOT NULL UNIQUE,
    password_hash  TEXT NOT NULL,
    whatsapp       TEXT NOT NULL,           -- 8 dígitos, sin el 591
    bio            TEXT,
    foto           TEXT NOT NULL DEFAULT 'default.svg',
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Clases publicadas por cada profesor
CREATE TABLE clases (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    profesor_id       INTEGER NOT NULL REFERENCES profesores(id),
    subcategoria_id   INTEGER NOT NULL REFERENCES subcategorias(id),
    nivel             TEXT NOT NULL,
    zona              TEXT NOT NULL,
    horario           TEXT NOT NULL,
    precio            REAL NOT NULL,        -- en Bs por mes
    descripcion       TEXT NOT NULL,
    logros            TEXT,                 -- opcional: resultados obtenidos
    clics_whatsapp    INTEGER NOT NULL DEFAULT 0,
    fecha_publicacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Mensajes enviados desde la página Contacto (dirigidos a Nexora)
CREATE TABLE contactos (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre      TEXT NOT NULL,
    email       TEXT NOT NULL,
    telefono    TEXT NOT NULL,
    motivo      TEXT NOT NULL,
    mensaje     TEXT NOT NULL,
    fecha_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================================
-- DATOS DE EJEMPLO
-- =====================================================================

INSERT INTO categorias (nombre, color, icono, descripcion) VALUES
('Matemáticas y Ciencias',  'primary',   'calculator',        'Refuerzo en números, fórmulas y experimentos.'),
('Lenguaje e Idiomas',      'success',   'translate',         'Lectura, redacción e inglés para el colegio.'),
('Informática',             'info',      'laptop',            'Computación, ofimática y primeros pasos en programación.'),
('Comercio y Contabilidad', 'warning',   'graph-up-arrow',    'Contabilidad y emprendimiento para el bachillerato técnico.'),
('Belleza',                 'danger',    'scissors',          'Apoyo práctico para la especialidad técnica de belleza integral.'),
('Arte y Música',           'dark',      'music-note-beamed', 'Dibujo, instrumentos y expresión artística.'),
('Nivelación escolar',      'secondary', 'backpack',          'Tareas dirigidas y apoyo general para primaria.');

INSERT INTO subcategorias (categoria_id, nombre) VALUES
(1, 'Matemáticas'), (1, 'Física'), (1, 'Química'), (1, 'Biología'),
(2, 'Lenguaje'), (2, 'Inglés'), (2, 'Lectura y redacción'),
(3, 'Computación básica'), (3, 'Office'), (3, 'Programación'),
(4, 'Contabilidad'), (4, 'Emprendimiento'),
(5, 'Peluquería'), (5, 'Manicure'), (5, 'Maquillaje'),
(6, 'Dibujo'), (6, 'Guitarra'), (6, 'Música'),
(7, 'Tareas dirigidas'), (7, 'Primaria general');

-- Profesores de ejemplo. Contraseña de todos: nexora123
-- Los números de WhatsApp son ficticios: regístrense con su propio número para probar.
INSERT INTO profesores (nombre, email, password_hash, whatsapp, bio) VALUES
('María Fernanda Rojas', 'maria@nexora.bo',
 'scrypt:32768:8:1$L99wjgNrA19CituU$59d7c60b8c8ae7471dcd058d65305a5cb9e901230fde92e77b37edaaf505bca6ef969e7cd2d6a2b5dea74350294d915e3b2371f8d2d4948244d33dfae5977d12',
 '00000001', 'Licenciada en Matemáticas. 8 años preparando estudiantes de secundaria para exámenes y olimpiadas.'),
('Carlos Andrés Suárez', 'carlos@nexora.bo',
 'scrypt:32768:8:1$L99wjgNrA19CituU$59d7c60b8c8ae7471dcd058d65305a5cb9e901230fde92e77b37edaaf505bca6ef969e7cd2d6a2b5dea74350294d915e3b2371f8d2d4948244d33dfae5977d12',
 '00000002', 'Ingeniero de sistemas. Enseña computación y programación con proyectos prácticos.'),
('Lucía Paz Ortiz', 'lucia@nexora.bo',
 'scrypt:32768:8:1$L99wjgNrA19CituU$59d7c60b8c8ae7471dcd058d65305a5cb9e901230fde92e77b37edaaf505bca6ef969e7cd2d6a2b5dea74350294d915e3b2371f8d2d4948244d33dfae5977d12',
 '00000003', 'Profesora de inglés y lenguaje. Clases dinámicas con juegos y lectura guiada.'),
('Rosa Elena Vaca', 'rosa@nexora.bo',
 'scrypt:32768:8:1$L99wjgNrA19CituU$59d7c60b8c8ae7471dcd058d65305a5cb9e901230fde92e77b37edaaf505bca6ef969e7cd2d6a2b5dea74350294d915e3b2371f8d2d4948244d33dfae5977d12',
 '00000004', 'Técnica en belleza integral con academia propia en El Dorado Norte.'),
('Centro Aprender Juntos', 'aprender@nexora.bo',
 'scrypt:32768:8:1$L99wjgNrA19CituU$59d7c60b8c8ae7471dcd058d65305a5cb9e901230fde92e77b37edaaf505bca6ef969e7cd2d6a2b5dea74350294d915e3b2371f8d2d4948244d33dfae5977d12',
 '00000005', 'Centro de apoyo escolar con 3 docentes. Tareas dirigidas y contabilidad para BTH.');

INSERT INTO clases (profesor_id, subcategoria_id, nivel, zona, horario, precio, descripcion, logros, clics_whatsapp) VALUES
(1, 1,  'Secundaria', 'La Luján (Av. Virgen de Luján)', 'Lun, Mié y Vie 15:00 - 17:00', 200, 'Álgebra, trigonometría y preparación para exámenes trimestrales.', 'El 85% de mis estudiantes aprobó el último trimestre.', 24),
(1, 2,  'Secundaria', 'La Luján (Av. Virgen de Luján)', 'Mar y Jue 15:00 - 16:30',      180, 'Física de 4to a 6to de secundaria con ejercicios resueltos paso a paso.', NULL, 9),
(1, 1,  'Primaria',   'El Dorado Norte',                'Sábados 09:00 - 11:00',        120, 'Operaciones básicas, fracciones y problemas para 4to a 6to de primaria.', NULL, 5),
(2, 8,  'Todos los niveles', 'El Bateón',               'Lun a Vie 18:00 - 19:00',      150, 'Uso de la computadora, internet seguro y correo electrónico.', NULL, 7),
(2, 10, 'Secundaria', 'El Bateón',                      'Sábados 14:00 - 17:00',        250, 'Introducción a la programación con Python y páginas web.', '3 estudiantes ganaron la feria de ciencias del colegio.', 18),
(3, 6,  'Primaria',   'Magisterio Santa María',         'Mar y Jue 16:00 - 17:30',      160, 'Inglés con canciones, juegos y vocabulario del día a día.', NULL, 12),
(3, 7,  'Secundaria', 'Magisterio Santa María',         'Miércoles 17:00 - 19:00',      140, 'Comprensión lectora, ortografía y redacción de ensayos.', NULL, 3),
(4, 13, 'Secundaria', 'El Dorado Norte',                'Sábados 08:00 - 12:00',        220, 'Cortes, peinados y práctica para la especialidad técnica de belleza integral.', 'Más de 40 estudiantes egresados con su práctica aprobada.', 15),
(4, 14, 'Todos los niveles', 'El Dorado Norte',         'Domingos 09:00 - 11:00',       100, 'Técnicas de manicure, cuidado de uñas y decoración.', NULL, 4),
(5, 19, 'Primaria',   'Zona Norte (Carretera Norte)',   'Lun a Vie 14:00 - 17:00',      250, 'Tareas dirigidas todos los días con merienda incluida.', 'Atendemos a más de 30 familias del barrio.', 21),
(5, 11, 'Secundaria', 'Zona Norte (Carretera Norte)',   'Mar y Jue 17:00 - 18:30',      180, 'Contabilidad básica para el bachillerato técnico humanístico.', NULL, 6),
(2, 17, 'Todos los niveles', 'La Luján (Av. Virgen de Luján)', 'Viernes 19:00 - 20:30', 130, 'Guitarra desde cero: acordes, ritmos y canciones populares.', NULL, 2);
