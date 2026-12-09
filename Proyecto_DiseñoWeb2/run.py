"""Punto de entrada de Nexora.

Primera vez:  flask --app run init-db
Para correr:  python run.py   y abrir http://127.0.0.1:5000
"""
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
