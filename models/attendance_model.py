from db import fetch_all, execute_commit


def list_attendance():
    return fetch_all(
        """
        SELECT a.attendance_id, s.name AS student_name, c.course_name, a.attendance_percentage, a.student_id, a.course_id
        FROM attendance a
        INNER JOIN student s ON s.student_id = a.student_id
        INNER JOIN course c ON c.course_id = a.course_id
        ORDER BY a.attendance_id DESC
        """
    )


def upsert_attendance(student_id, course_id, attendance_percentage):
    execute_commit(
        """
        INSERT INTO attendance (student_id, course_id, attendance_percentage)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE attendance_percentage = VALUES(attendance_percentage)
        """,
        (student_id, course_id, attendance_percentage),
    )


def delete_attendance(attendance_id):
    execute_commit("DELETE FROM attendance WHERE attendance_id = %s", (attendance_id,))
