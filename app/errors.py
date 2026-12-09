"""Error pages."""

from flask import render_template

from app.extensions import db


def register_error_handlers(app):
    @app.errorhandler(403)
    def forbidden(error):
        return render_template("errors/403.html"), 403

    @app.errorhandler(500)
    def server_error(error):
        # Undo any half-finished database change so the next request starts clean.
        db.session.rollback()
        app.logger.error("Server error: %s", getattr(error, "original_exception", error))
        # Rendered straight from the Jinja environment, without Flask's context
        # processors: Flask-Login's one loads current_user from the database,
        # which fails again when the database is the problem (defect DEF-B03).
        return app.jinja_env.get_template("errors/500.html").render(), 500
