import os
from flask import Flask
from dotenv import load_dotenv
from app.database import db
from app.routes.users import users_bp
from app.routes.tasks import tasks_bp

def create_app(): # Factory

    app = Flask(__name__) # Se crea la instancia

    # Configurar el traductor de SQLAlchemy, que instanciamos en database.py
    load_dotenv()
    database_url = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    db.init_app(app) # Le indico al traductor donde tiene que trabajar (cual base de datos)

    # Registrar rutas
    app.register_blueprint(users_bp)
    app.register_blueprint(tasks_bp)

    @app.route("/ping") # Registra la funcion ping() como endpoint de la URL /ping (no modifica la funcion)
    def ping():
        return {"status": "ok"}

    @app.errorhandler(404)
    def not_found(error):
        return {"error": "not found"}, 404

    return app