from db import fetch_all, execute_commit


def list_enrollments():
    return fetch_all(
        """
        SELECT e.enroll_id, s.name AS student_name, c.course_name, e.student_id, e.course_id
        FROM enrollment e
        INNER JOIN student s ON s.student_id = e.student_id
        INNER JOIN course c ON c.course_id = e.course_id
        ORDER BY e.enroll_id DESC
        """
    )


def create_enrollment(student_id, course_id):
    execute_commit(
        "INSERT INTO enrollment (student_id, course_id) VALUES (%s, %s)",
        (student_id, course_id),
    )


def delete_enrollment(enroll_id):
    execute_commit("DELETE FROM enrollment WHERE enroll_id = %s", (enroll_id,))
