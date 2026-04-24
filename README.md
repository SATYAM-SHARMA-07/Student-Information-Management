# Student Management System (Flask + MySQL)

A complete full-stack Student Management System with role-based authentication for **Student** and **Admin**.

## Project Structure

```text
Student-Information-Management/
├── app.py
├── config.py
├── db.py
├── requirements.txt
├── schema.sql
├── models/
│   ├── admin_model.py
│   ├── attendance_model.py
│   ├── course_model.py
│   ├── enrollment_model.py
│   ├── marks_model.py
│   └── student_model.py
├── routes/
│   ├── admin_routes.py
│   ├── auth_routes.py
│   ├── student_routes.py
│   └── utils.py
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── admin_attendance.html
    ├── admin_courses.html
    ├── admin_dashboard.html
    ├── admin_enrollments.html
    ├── admin_marks.html
    ├── admin_students.html
    ├── base.html
    ├── login.html
    └── student_dashboard.html
```

## Features

- Role-based login with one login page (Student/Admin).
- Session-based authentication persistence.
- Student dashboard:
  - Profile
  - Enrolled courses
  - Marks & grades
  - Attendance percentage
- Admin dashboard:
  - CRUD for students
  - CRUD for courses
  - Course enrollment assignment/removal
  - Add/update/delete marks
  - Add/update/delete attendance
- Secure parameterized database queries across all operations.

## Database Setup (MySQL)

1. Create DB and tables:
   ```bash
   mysql -u root -p < schema.sql
   ```

2. Default seeded credentials:
   - Admin: `admin@example.com` / `admin123`
   - Student: `student@example.com` / `student123`

## Run Locally

1. Create virtual environment and install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Set environment variables (optional if using defaults):
   ```bash
   export SECRET_KEY='your-secret-key'
   export MYSQL_HOST='localhost'
   export MYSQL_PORT='3306'
   export MYSQL_USER='root'
   export MYSQL_PASSWORD='root'
   export MYSQL_DATABASE='student_management'
   ```

3. Start Flask app:
   ```bash
   python app.py
   ```

4. Open in browser:
   ```
   http://127.0.0.1:5000
   ```

## Notes

- This project intentionally uses plain-text passwords to keep the sample concise and beginner-friendly. For production, use hashed passwords (`werkzeug.security`).
- Any admin update is saved immediately to MySQL and visible after refresh.
