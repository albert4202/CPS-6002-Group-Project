"""Logging in and out (requirements R6.1, R6.3 and R6.4)."""

from urllib.parse import urlsplit

from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app.extensions import db, login_manager
from app.models import User

bp = Blueprint("auth", __name__)

LOGIN_ERROR = "Invalid email or password"


@login_manager.user_loader
def load_user(user_id):
    """Flask-Login calls this on each request to find the logged-in user."""
    return db.session.get(User, int(user_id))


def is_safe_redirect(target):
    """Only allow redirects to pages on this site.

    The login page accepts ?next=/some/page so users return to where they were.
    Without this check, an attacker could send a link that redirects to their
    own website after logging in (an "open redirect").
    """
    if not target or not target.startswith("/") or target.startswith("//"):
        return False
    if "\\" in target:
        return False
    parts = urlsplit(target)
    return not parts.scheme and not parts.netloc


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    error = None
    email = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()

        if user is None or not user.check_password(password):
            # Same message whether the email or the password was wrong, so the
            # page does not reveal which email addresses have accounts.
            error = LOGIN_ERROR
            current_app.logger.warning("Failed login attempt for email=%r", email)
        else:
            login_user(user)
            current_app.logger.info("User %s logged in", user.email)
            flash(f"Welcome, {user.name}.", "success")
            next_page = request.args.get("next")
            if not is_safe_redirect(next_page):
                next_page = url_for("main.index")
            return redirect(next_page)

    status = 401 if error else 200
    return render_template("auth/login.html", error=error, email=email), status


@bp.route("/logout", methods=["POST"])
@login_required
def logout():
    current_app.logger.info("User %s logged out", current_user.email)
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.index"))
