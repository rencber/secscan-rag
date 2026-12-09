"""Notes API. Reviewed: no known vulnerabilities (false-positive control)."""
import secrets
import sqlite3

from flask import Flask, abort, g, request
from markupsafe import escape

app = Flask(__name__)


def db():
    if "db" not in g:
        g.db = sqlite3.connect("notes.db")
    return g.db


@app.post("/notes")
def create_note():
    body = request.json.get("body", "")
    if len(body) > 10_000:
        abort(413)
    note_id = secrets.token_urlsafe(16)
    db().execute("INSERT INTO notes (id, owner, body) VALUES (?, ?, ?)", (note_id, g.user_id, body))
    db().commit()
    return {"id": note_id}


@app.get("/notes/<note_id>")
def read_note(note_id):
    row = db().execute("SELECT body FROM notes WHERE id = ? AND owner = ?", (note_id, g.user_id)).fetchone()
    if row is None:
        abort(404)
    return f"<pre>{escape(row[0])}</pre>"
