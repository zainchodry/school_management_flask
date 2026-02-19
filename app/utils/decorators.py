from functools import wraps
from flask_login import current_user
from flask import abort, flash, redirect, url_for


def role_required(*roles):
    
    def wrapper(view_func):
        @wraps(view_func)
        def decorated_view(*args, **kwargs):

            if not current_user.is_authenticated:
                flash("Please login first.", "warning")
                return redirect(url_for("auth.login"))

            if current_user.role not in roles:
                flash("You do not have permission to access this page.", "danger")
                return abort(403)

            return view_func(*args, **kwargs)

        return decorated_view

    return wrapper

from flask import current_app


