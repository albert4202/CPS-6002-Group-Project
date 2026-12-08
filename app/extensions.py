"""Flask extensions, created here once and connected to the app in create_app."""

from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()

login_manager = LoginManager()
login_manager.login_view = "auth.login"  # where users who are not logged in are sent
login_manager.login_message = "Please log in to see that page."
login_manager.login_message_category = "info"

# Adds a hidden token to every form so other websites cannot submit forms
# on a logged-in user's behalf (cross-site request forgery).
csrf = CSRFProtect()
