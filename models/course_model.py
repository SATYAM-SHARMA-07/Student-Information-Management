from db import fetch_all, execute_commit


def list_courses():
    return fetch_all("SELECT * FROM course ORDER BY course_id DESC")


def create_course(course_name, credits):
    execute_commit(
        "INSERT INTO course (course_name, credits) VALUES (%s, %s)",
        (course_name, credits),
    )


def update_course(course_id, course_name, credits):
    execute_commit(
        "UPDATE course SET course_name = %s, credits = %s WHERE course_id = %s",
        (course_name, credits, course_id),
    )


def delete_course(course_id):
    execute_commit("DELETE FROM course WHERE course_id = %s", (course_id,))
