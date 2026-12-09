from flask import Flask
from config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Base de datos (conexión y comando init-db)
    from app.database import db
    db.init_app(app)

    # Controladores (cada uno agrupa las rutas de una parte del sitio)
    from app.controllers.main_controller import main_bp
    from app.controllers.servicios_controller import servicios_bp
    from app.controllers.contact_controller import contact_bp
    from app.controllers.profesor_controller import profesor_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(servicios_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(profesor_bp)

    # Variables disponibles en TODAS las plantillas
    @app.context_processor
    def datos_globales():
        return {'nexora': app.config['NEXORA']}

    return app
