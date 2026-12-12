from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)
app.config["DATABASE"] = os.getenv("DATABASE", "students.db")


def connect():
    db = sqlite3.connect(app.config["DATABASE"])
    db.row_factory = sqlite3.Row
    return db


def init_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                department TEXT NOT NULL
            )
        """)


@app.route("/")
def index():
    with connect() as db:
        students = db.execute(
            "SELECT * FROM students"
        ).fetchall()
    return render_template("index.html", students=students)


@app.route("/add", methods=["POST"])
def add():
    with connect() as db:
        db.execute(
            "INSERT INTO students (name,email,department) VALUES (?,?,?)",
            (request.form["name"],
             request.form["email"],
             request.form["department"])
        )
    return redirect("/")


@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    with connect() as db:
        db.execute(
            "UPDATE students SET name=?, email=?, department=? WHERE id=?",
            (request.form["name"],
             request.form["email"],
             request.form["department"], id)
        )
    return redirect("/")


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    with connect() as db:
        db.execute("DELETE FROM students WHERE id=?", (id,))
    return redirect("/")


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)