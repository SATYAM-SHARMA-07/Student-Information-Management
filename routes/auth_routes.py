from flask import Blueprint, render_template, request, redirect, session, url_for, flash
from models.student_model import get_student_by_email
from models.admin_model import get_admin_by_email


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        role = request.form.get("role")

        if role == "student":
            user = get_student_by_email(email)
        elif role == "admin":
            user = get_admin_by_email(email)
        else:
            user = None

        if user and user.get("password") == password:
            session["user_id"] = user["student_id"] if role == "student" else user["admin_id"]
            session["role"] = role
            session["name"] = user["name"]
            flash("Login successful.", "success")
            if role == "admin":
                return redirect(url_for("admin.dashboard"))
            return redirect(url_for("student.dashboard"))

        flash("Invalid credentials or role selection.", "error")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))
