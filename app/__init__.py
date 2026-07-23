from flask import Flask
from app.routes.books import books_bp
from app.routes.health import health_bp
from app.config import conf_by_name

def create_app(config_class):
    app = Flask(__name__)
    app.config.from_object(conf_by_name[config_class])

    app.register_blueprint(books_bp)
    app.register_blueprint(health_bp)

    return app