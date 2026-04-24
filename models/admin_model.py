from db import fetch_one


def get_admin_by_email(email):
    return fetch_one("SELECT * FROM admin WHERE email = %s", (email,))
