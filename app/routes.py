"""Pages that are not tied to one feature (home page, health check)."""

from flask import Blueprint, render_template

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/health")
def health():
    """Simple check that the app is running (used later by CI and load tests)."""
    return {"status": "ok"}
