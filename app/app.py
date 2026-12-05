
import os
import time
import psycopg2

from flask import Flask, render_template, request, redirect, url_for, flash
from psycopg2.extras import RealDictCursor

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "development-key")

# Connexion à PostgreSQL
def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "gestion_taches"),
        user=os.getenv("DB_USER", "admin"),
        password=os.getenv("DB_PASSWORD", "cloud123"),
        port=5432
    )

# Création de la table des tâches
def init_db():
    for attempt in range(20):
        conn = None
        try:
            conn = get_connection()
            with conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS tasks (
                            id SERIAL PRIMARY KEY,
                            title VARCHAR(200) NOT NULL,
                            completed BOOLEAN DEFAULT FALSE,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                    """)
            return
        except psycopg2.OperationalError:
            print("En attente de PostgreSQL...")
            time.sleep(2)
        finally:
            if conn is not None:
                conn.close()

    raise RuntimeError("Impossible de se connecter à PostgreSQL")

# Afficher les tâches et ajouter une tâche
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title", "").strip()

        if title:
            conn = get_connection()
            try:
                with conn:
                    with conn.cursor() as cur:
                        cur.execute(
                            "INSERT INTO tasks (title) VALUES (%s)",
                            (title,)
                        )
            finally:
                conn.close()

            flash("Tâche ajoutée avec succès !")
        else:
            flash("Veuillez saisir une tâche.")

        return redirect(url_for("index"))

    conn = get_connection()
    try:
        with conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute("SELECT * FROM tasks ORDER BY id DESC")
                tasks = cur.fetchall()
    finally:
        conn.close()

    return render_template("index.html", tasks=tasks)

# Modifier une tâche
@app.route("/tasks/<int:task_id>/edit", methods=["POST"])
def edit_task(task_id):
    title = request.form.get("title", "").strip()

    if title:
        conn = get_connection()
        try:
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "UPDATE tasks SET title = %s WHERE id = %s",
                        (title, task_id)
                    )
        finally:
            conn.close()

        flash("Tâche modifiée avec succès !")

    return redirect(url_for("index"))

# Marquer une tâche comme terminée ou non terminée
@app.route("/tasks/<int:task_id>/toggle", methods=["POST"])
def toggle_task(task_id):
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE tasks SET completed = NOT completed WHERE id = %s",
                    (task_id,)
                )
    finally:
        conn.close()

    return redirect(url_for("index"))

# Supprimer une tâche
@app.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM tasks WHERE id = %s",
                    (task_id,)
                )
    finally:
        conn.close()

    flash("Tâche supprimée.")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=False)
