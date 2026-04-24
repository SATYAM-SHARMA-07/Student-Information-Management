from db import fetch_one, fetch_all, execute_commit


def get_student_by_email(email):
    return fetch_one("SELECT * FROM student WHERE email = %s", (email,))


def get_student_profile(student_id):
    return fetch_one(
        """
        SELECT student_id, name, email, department, year
        FROM student
        WHERE student_id = %s
        """,
        (student_id,),
    )


def list_students():
    return fetch_all(
        """
        SELECT student_id, name, email, department, year
        FROM student
        ORDER BY student_id DESC
        """
    )


def create_student(name, email, password, department, year):
    return execute_commit(
        """
        INSERT INTO student (name, email, password, department, year)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (name, email, password, department, year),
    )


def update_student(student_id, name, email, department, year):
    execute_commit(
        """
        UPDATE student
        SET name = %s, email = %s, department = %s, year = %s
        WHERE student_id = %s
        """,
        (name, email, department, year, student_id),
    )


def delete_student(student_id):
    execute_commit("DELETE FROM student WHERE student_id = %s", (student_id,))


def get_student_courses(student_id):
    return fetch_all(
        """
        SELECT c.course_id, c.course_name, c.credits
        FROM enrollment e
        INNER JOIN course c ON c.course_id = e.course_id
        WHERE e.student_id = %s
        ORDER BY c.course_name
        """,
        (student_id,),
    )


def get_student_marks(student_id):
    return fetch_all(
        """
        SELECT c.course_name, m.marks, m.grade
        FROM marks m
        INNER JOIN course c ON c.course_id = m.course_id
        WHERE m.student_id = %s
        ORDER BY c.course_name
        """,
        (student_id,),
    )


def get_student_attendance(student_id):
    return fetch_all(
        """
        SELECT c.course_name, a.attendance_percentage
        FROM attendance a
        INNER JOIN course c ON c.course_id = a.course_id
        WHERE a.student_id = %s
        ORDER BY c.course_name
        """,
        (student_id,),
    )
