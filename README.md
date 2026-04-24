# 🎓 Student Management System (Flask + MySQL)

A complete full-stack **Student Management System** built using **Flask** and **MySQL**, featuring role-based authentication for **Admin** and **Student** with a modern UI.

---

## 🚀 Features

### 👨‍🎓 Student Panel

* View personal profile
* View enrolled courses
* Check marks and grades
* Track attendance percentage

### 🛠️ Admin Panel

* Add / Update / Delete students
* Manage courses
* Assign & remove enrollments
* Add / Update / Delete marks
* Add / Update / Delete attendance

### 🔐 Authentication

* Single login page for Admin & Student
* Session-based login system
* Role-based access control

---
## 🖼️ Screenshots

### 🔑 Login Page

![Login](screenshots/login_page.png)

### 📊 Student Dashboard (Profile)

![Student Profile](screenshots/student_profile.png)

### 📈 Student Marks & Attendance

![Student Marks](screenshots/student_marks_attendence.png)

### 🛠️ Admin Dashboard

![Admin Dashboard](screenshots/admin_dashboard.png)

### 👨‍🎓 Manage Students

![Students](screenshots/admin_student.png)

### 📝 Manage Marks

![Marks](screenshots/admin_marks.png)


---

## 🏗️ Project Structure

```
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

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS
* **Backend:** Flask (Python)
* **Database:** MySQL
* **Architecture:** MVC Pattern

---

## ⚙️ Database Setup (MySQL)

Run the following command:

```
mysql -u root -p < schema.sql
```

### 🔑 Default Credentials

| Role    | Email                                             | Password   |
| ------- | ------------------------------------------------- | ---------- |
| Admin   | [admin@example.com](mailto:admin@example.com)     | admin123   |
| Student | [student@example.com](mailto:student@example.com) | student123 |

---

## ▶️ Run Locally

### 1️⃣ Create Virtual Environment

```
python -m venv .venv
```

### 2️⃣ Activate Environment

```
source .venv/bin/activate      # Mac/Linux
.venv\Scripts\activate         # Windows
```

### 3️⃣ Install Requirements

```
pip install -r requirements.txt
```

### 4️⃣ Configure Environment (Optional)

```
export SECRET_KEY='your-secret-key'
export MYSQL_HOST='localhost'
export MYSQL_PORT='3306'
export MYSQL_USER='root'
export MYSQL_PASSWORD='root'
export MYSQL_DATABASE='student_management'
```

### 5️⃣ Run Application

```
python app.py
```

### 🌐 Open in Browser

```
http://127.0.0.1:5000
```

---

## 📊 Key Functionalities

* Real-time database updates using MySQL
* Relational database design using ER concepts
* SQL queries with joins, aggregates, and subqueries
* Normalized database (up to 3NF)

---

---

## 🎯 Future Improvements

* Password encryption & security
* Graphs for marks & attendance 📈
* Student ranking system 🏆
* REST API integration
* Deployment (Render / AWS / Docker)

---

## 👨‍💻 Author

**Satyam Sharma**
B.Tech CSE – SRM AP

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
