from flask import Blueprint, render_template, request, redirect, url_for, flash
from routes.utils import login_required
from models.student_model import list_students, create_student, update_student, delete_student
from models.course_model import list_courses, create_course, update_course, delete_course
from models.enrollment_model import list_enrollments, create_enrollment, delete_enrollment
from models.marks_model import list_marks, upsert_marks, delete_marks
from models.attendance_model import list_attendance, upsert_attendance, delete_attendance


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/dashboard")
@login_required(role="admin")
def dashboard():
    return render_template("admin_dashboard.html")


@admin_bp.route("/students", methods=["GET", "POST"])
@login_required(role="admin")
def students():
    if request.method == "POST":
        create_student(
            request.form.get("name"),
            request.form.get("email"),
            request.form.get("password"),
            request.form.get("department"),
            request.form.get("year"),
        )
        flash("Student added successfully.", "success")
        return redirect(url_for("admin.students"))

    return render_template("admin_students.html", students=list_students())


@admin_bp.route("/students/update/<int:student_id>", methods=["POST"])
@login_required(role="admin")
def update_student_route(student_id):
    update_student(
        student_id,
        request.form.get("name"),
        request.form.get("email"),
        request.form.get("department"),
        request.form.get("year"),
    )
    flash("Student updated.", "success")
    return redirect(url_for("admin.students"))


@admin_bp.route("/students/delete/<int:student_id>", methods=["POST"])
@login_required(role="admin")
def delete_student_route(student_id):
    delete_student(student_id)
    flash("Student deleted.", "success")
    return redirect(url_for("admin.students"))


@admin_bp.route("/courses", methods=["GET", "POST"])
@login_required(role="admin")
def courses():
    if request.method == "POST":
        create_course(request.form.get("course_name"), request.form.get("credits"))
        flash("Course added successfully.", "success")
        return redirect(url_for("admin.courses"))

    return render_template("admin_courses.html", courses=list_courses())


@admin_bp.route("/courses/update/<int:course_id>", methods=["POST"])
@login_required(role="admin")
def update_course_route(course_id):
    update_course(course_id, request.form.get("course_name"), request.form.get("credits"))
    flash("Course updated.", "success")
    return redirect(url_for("admin.courses"))


@admin_bp.route("/courses/delete/<int:course_id>", methods=["POST"])
@login_required(role="admin")
def delete_course_route(course_id):
    delete_course(course_id)
    flash("Course deleted.", "success")
    return redirect(url_for("admin.courses"))


@admin_bp.route("/enrollments", methods=["GET", "POST"])
@login_required(role="admin")
def enrollments():
    if request.method == "POST":
        create_enrollment(request.form.get("student_id"), request.form.get("course_id"))
        flash("Enrollment created.", "success")
        return redirect(url_for("admin.enrollments"))

    return render_template(
        "admin_enrollments.html",
        enrollments=list_enrollments(),
        students=list_students(),
        courses=list_courses(),
    )


@admin_bp.route("/enrollments/delete/<int:enroll_id>", methods=["POST"])
@login_required(role="admin")
def delete_enrollment_route(enroll_id):
    delete_enrollment(enroll_id)
    flash("Enrollment deleted.", "success")
    return redirect(url_for("admin.enrollments"))


@admin_bp.route("/marks", methods=["GET", "POST"])
@login_required(role="admin")
def marks():
    if request.method == "POST":
        upsert_marks(
            request.form.get("student_id"),
            request.form.get("course_id"),
            request.form.get("marks"),
            request.form.get("grade"),
        )
        flash("Marks added/updated.", "success")
        return redirect(url_for("admin.marks"))

    return render_template(
        "admin_marks.html",
        marks_records=list_marks(),
        students=list_students(),
        courses=list_courses(),
    )


@admin_bp.route("/marks/delete/<int:marks_id>", methods=["POST"])
@login_required(role="admin")
def delete_marks_route(marks_id):
    delete_marks(marks_id)
    flash("Marks record deleted.", "success")
    return redirect(url_for("admin.marks"))


@admin_bp.route("/attendance", methods=["GET", "POST"])
@login_required(role="admin")
def attendance():
    if request.method == "POST":
        upsert_attendance(
            request.form.get("student_id"),
            request.form.get("course_id"),
            request.form.get("attendance_percentage"),
        )
        flash("Attendance added/updated.", "success")
        return redirect(url_for("admin.attendance"))

    return render_template(
        "admin_attendance.html",
        attendance_records=list_attendance(),
        students=list_students(),
        courses=list_courses(),
    )


@admin_bp.route("/attendance/delete/<int:attendance_id>", methods=["POST"])
@login_required(role="admin")
def delete_attendance_route(attendance_id):
    delete_attendance(attendance_id)
    flash("Attendance record deleted.", "success")
    return redirect(url_for("admin.attendance"))
