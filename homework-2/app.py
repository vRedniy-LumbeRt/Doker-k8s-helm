import os

import psycopg
from flask import Flask, jsonify, request
from psycopg.rows import dict_row

app = Flask(__name__)


def connect_db():
    return psycopg.connect(
        os.environ["DATABASE_URL"], row_factory=dict_row, connect_timeout=3
    )


def init_db():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id SERIAL PRIMARY KEY,
                text TEXT NOT NULL
            )
        """)


@app.get("/ready")
def readiness():
    try:
        with connect_db() as conn:
            conn.execute("SELECT 1 FROM notes LIMIT 1")
    except psycopg.Error:
        return jsonify(status="unavailable"), 503
    return jsonify(status="ready")


@app.get("/notes")
def get_notes():
    with connect_db() as conn:
        notes = conn.execute("SELECT id, text FROM notes ORDER BY id").fetchall()
    return jsonify(notes)


@app.post("/notes")
def add_note():
    data = request.get_json(silent=True)
    text = data.get("text") if isinstance(data, dict) else None

    if not isinstance(text, str) or not text.strip():
        return jsonify(error="Field 'text' must be a non-empty string"), 400

    with connect_db() as conn:
        note = conn.execute(
            "INSERT INTO notes (text) VALUES (%s) RETURNING id, text",
            (text.strip(),),
        ).fetchone()

    return jsonify(note), 201


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8080)
