from flask import Blueprint, render_template, session
from routes.utils import login_required
from models.student_model import (
    get_student_profile,
    get_student_courses,
    get_student_marks,
    get_student_attendance,
)


student_bp = Blueprint("student", __name__, url_prefix="/student")


@student_bp.route("/dashboard")
@login_required(role="student")
def dashboard():
    student_id = session["user_id"]
    profile = get_student_profile(student_id)
    courses = get_student_courses(student_id)
    marks = get_student_marks(student_id)
    attendance = get_student_attendance(student_id)

    return render_template(
        "student_dashboard.html",
        profile=profile,
        courses=courses,
        marks=marks,
        attendance=attendance,
    )
