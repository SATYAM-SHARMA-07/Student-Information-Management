from functools import wraps
from flask import session, redirect, url_for, flash


def login_required(role=None):
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            if "user_id" not in session:
                flash("Please login first.", "error")
                return redirect(url_for("auth.login"))
            if role and session.get("role") != role:
                flash("You are not authorized to access this page.", "error")
                if session.get("role") == "admin":
                    return redirect(url_for("admin.dashboard"))
                return redirect(url_for("student.dashboard"))
            return f(*args, **kwargs)

        return wrapped

    return decorator
