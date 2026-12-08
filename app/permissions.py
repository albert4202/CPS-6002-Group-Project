"""Who is allowed to do what (requirement R6.2 in docs/requirements.md).

All permission rules live in this one table, so every page uses the same
rules and the tests can check them in one place.
"""

from functools import wraps

from flask import abort
from flask_login import current_user, login_required

PERMISSIONS = {
    "view_equipment": {"admin", "technician", "staff"},
    "manage_equipment": {"admin"},
    "change_status": {"admin", "technician"},
    "book_equipment": {"admin", "technician", "staff"},
    "cancel_own_booking": {"admin", "technician", "staff"},
    "cancel_any_booking": {"admin"},
    "report_fault": {"admin", "technician", "staff"},
    "manage_maintenance": {"admin", "technician"},
    "view_reports": {"admin", "technician"},
    "manage_users": {"admin"},
}


def can(user, action):
    """Return True if the user's role allows the action.

    Users who are not logged in can do nothing, and an unknown action is
    always refused, so a typo can never accidentally grant access.
    """
    if user is None or not getattr(user, "is_authenticated", False):
        return False
    return user.role in PERMISSIONS.get(action, set())


def permission_required(action):
    """Decorator for a page that needs a permission.

    Not logged in: redirected to the login page (handled by login_required).
    Logged in without permission: 403 Forbidden.
    """

    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if not can(current_user, action):
                abort(403)
            return view(*args, **kwargs)

        return wrapped

    return decorator
