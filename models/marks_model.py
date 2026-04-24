from db import fetch_all, execute_commit


def list_marks():
    return fetch_all(
        """
        SELECT m.marks_id, s.name AS student_name, c.course_name, m.marks, m.grade, m.student_id, m.course_id
        FROM marks m
        INNER JOIN student s ON s.student_id = m.student_id
        INNER JOIN course c ON c.course_id = m.course_id
        ORDER BY m.marks_id DESC
        """
    )


def upsert_marks(student_id, course_id, marks, grade):
    execute_commit(
        """
        INSERT INTO marks (student_id, course_id, marks, grade)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE marks = VALUES(marks), grade = VALUES(grade)
        """,
        (student_id, course_id, marks, grade),
    )


def delete_marks(marks_id):
    execute_commit("DELETE FROM marks WHERE marks_id = %s", (marks_id,))
