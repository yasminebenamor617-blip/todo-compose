import os
import time
import pymysql
from flask import Flask, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)


def conn():
    return pymysql.connect(
        host=os.environ["MYSQL_HOST"],
        database=os.environ["MYSQL_DATABASE"],
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        autocommit=True,
    )


def init_db():
    for _ in range(15):
        try:
            c = conn()
            with c.cursor() as cur:
                cur.execute(
                    "CREATE TABLE IF NOT EXISTS tasks ("
                    "id INT AUTO_INCREMENT PRIMARY KEY, "
                    "title VARCHAR(255) NOT NULL, "
                    "done BOOLEAN NOT NULL DEFAULT FALSE)"
                )
            c.close()
            return
        except pymysql.err.OperationalError:
            time.sleep(2)


@app.route("/")
def index():
    c = conn()
    with c.cursor() as cur:
        cur.execute("SELECT id, title, done FROM tasks ORDER BY id")
        tasks = cur.fetchall()
    c.close()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if title:
        c = conn()
        with c.cursor() as cur:
            cur.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
        c.close()
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    c = conn()
    with c.cursor() as cur:
        cur.execute("UPDATE tasks SET done = NOT done WHERE id = %s", (task_id,))
    c.close()
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    c = conn()
    with c.cursor() as cur:
        cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    c.close()
    return redirect(url_for("index"))


@app.route("/api/tasks")
def api_tasks():
    c = conn()
    with c.cursor() as cur:
        cur.execute("SELECT id, title, done FROM tasks ORDER BY id")
        rows = cur.fetchall()
    c.close()
    return jsonify([{"id": r[0], "title": r[1], "done": bool(r[2])} for r in rows])


init_db()
