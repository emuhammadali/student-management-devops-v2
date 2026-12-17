import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from flask import Flask, abort, flash, redirect, render_template_string, request, url_for

SCHEMA = """CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    course TEXT NOT NULL,
    semester TEXT NOT NULL
)"""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Student Management System - DevOps Edition</title><style>
body{font:16px Arial,sans-serif;background:#101827;color:#edf2f7;margin:0;padding:32px}main{max-width:960px;margin:auto}h1{color:#fff}section{background:#1d2a3d;padding:22px;border-radius:10px;margin:18px 0}form.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}input{padding:11px;border-radius:5px;border:1px solid #394b63;background:#101827;color:white}button,a.button{padding:9px 13px;border:0;border-radius:5px;background:#0891d1;color:white;text-decoration:none;cursor:pointer}table{width:100%;border-collapse:collapse}td,th{text-align:left;padding:11px;border-bottom:1px solid #394b63}.actions{display:flex;gap:8px}.danger{background:#dc3545}.edit{background:#de8a08}.notice{color:#86efac}.error{color:#fca5a5}@media(max-width:600px){body{padding:14px}form.grid{grid-template-columns:1fr}table{font-size:13px}}
</style></head><body><main><h1>Student Management System - Deployed Version 2.0</h1><p>Add, view, update and delete student records.</p>
{% with messages=get_flashed_messages(with_categories=true) %}{% for category,message in messages %}<p class="{{category}}">{{message}}</p>{% endfor %}{% endwith %}
<section><h2>{{ 'Update Student' if student else 'Add Student' }}</h2><form class="grid" method="post" action="{{ url_for('update_student',student_id=student.id) if student else url_for('create_student') }}">
<input name="name" placeholder="Student name" required value="{{student.name if student else ''}}"><input name="email" type="email" placeholder="Email" required value="{{student.email if student else ''}}">
<input name="course" placeholder="Course" required value="{{student.course if student else ''}}"><input name="semester" placeholder="Semester" required value="{{student.semester if student else ''}}">
<button type="submit">{{ 'Save Changes' if student else 'Add Student' }}</button>{% if student %}<a class="button" href="{{url_for('index')}}">Cancel</a>{% endif %}</form></section>
<section><h2>All Students ({{ students|length }})</h2><table><thead><tr><th>ID</th><th>Name</th><th>Email</th><th>Course</th><th>Semester</th><th>Actions</th></tr></thead><tbody>
{% for s in students %}<tr><td>{{s.id}}</td><td>{{s.name}}</td><td>{{s.email}}</td><td>{{s.course}}</td><td>{{s.semester}}</td><td><div class="actions"><a class="button edit" href="{{url_for('edit_student',student_id=s.id)}}">Edit</a><form method="post" action="{{url_for('delete_student',student_id=s.id)}}" onsubmit="return confirm('Delete this student?')"><button class="danger">Delete</button></form></div></td></tr>{% else %}<tr><td colspan="6">No students added yet.</td></tr>{% endfor %}</tbody></table></section></main></body></html>"""


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY", "local-dev-key-change-me"),
        DATABASE=os.environ.get("DATABASE_PATH", str(Path(__file__).resolve().parent.parent / "data" / "students.db")),
    )
    if test_config:
        app.config.update(test_config)

    def connect_db():
        db_path = app.config["DATABASE"]
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(db_path)
        connection.row_factory = sqlite3.Row
        connection.execute(SCHEMA)
        return connection

    @contextmanager
    def database():
        connection = connect_db()
        try:
            yield connection
            connection.commit()
        finally:
            connection.close()

    @app.get("/")
    def index():
        with database() as db:
            students = db.execute("SELECT * FROM students ORDER BY id").fetchall()
        return render_template_string(PAGE, students=students, student=None)

    @app.post("/students")
    def create_student():
        values = [request.form.get(k, "").strip() for k in ("name", "email", "course", "semester")]
        if not all(values):
            flash("All fields are required.", "error")
        else:
            try:
                with database() as db:
                    db.execute("INSERT INTO students(name,email,course,semester) VALUES(?,?,?,?)", values)
                flash("Student added.", "notice")
            except sqlite3.IntegrityError:
                flash("Email already exists.", "error")
        return redirect(url_for("index"))

    @app.get("/students/<int:student_id>/edit")
    def edit_student(student_id):
        with database() as db:
            student = db.execute("SELECT * FROM students WHERE id=?", (student_id,)).fetchone()
            students = db.execute("SELECT * FROM students ORDER BY id").fetchall()
        if student is None:
            abort(404)
        return render_template_string(PAGE, students=students, student=student)

    @app.post("/students/<int:student_id>/update")
    def update_student(student_id):
        values = [request.form.get(k, "").strip() for k in ("name", "email", "course", "semester")]
        if not all(values):
            flash("All fields are required.", "error")
        else:
            try:
                with database() as db:
                    result = db.execute("UPDATE students SET name=?,email=?,course=?,semester=? WHERE id=?", [*values, student_id])
                    if result.rowcount == 0:
                        abort(404)
                flash("Student updated.", "notice")
            except sqlite3.IntegrityError:
                flash("Email already exists.", "error")
        return redirect(url_for("index"))

    @app.post("/students/<int:student_id>/delete")
    def delete_student(student_id):
        with database() as db:
            result = db.execute("DELETE FROM students WHERE id=?", (student_id,))
            if result.rowcount == 0:
                abort(404)
        flash("Student deleted.", "notice")
        return redirect(url_for("index"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
