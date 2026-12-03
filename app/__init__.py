"""Laboratory Equipment and Maintenance Management System.

`create_app` is an "application factory": it builds a new Flask app each
time it is called. Tests use this to get a fresh app with test settings.
"""

from flask import Flask

from config import Config


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    from app.routes import bp as main_bp

    app.register_blueprint(main_bp)

    return app
