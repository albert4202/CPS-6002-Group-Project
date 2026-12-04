"""Laboratory Equipment and Maintenance Management System.

`create_app` is an "application factory": it builds a new Flask app each
time it is called. Tests use this to get a fresh app with test settings.
"""

from flask import Flask

from app.extensions import db
from config import Config


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from app import models  # noqa: F401  (registers the tables with SQLAlchemy)
    from app.routes import bp as main_bp
    from app.seed import register_commands

    app.register_blueprint(main_bp)
    register_commands(app)

    return app
