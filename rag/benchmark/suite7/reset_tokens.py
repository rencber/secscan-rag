import hashlib
import hmac
import secrets
import subprocess
import sqlite3
from flask import Flask, request, abort, jsonify

app = Flask(__name__)
DB = "users.db"


def issue_token(email):
    token = secrets.token_urlsafe(32)
    digest = hashlib.sha256(token.encode()).hexdigest()
    with sqlite3.connect(DB) as conn:
        conn.execute("UPDATE users SET reset_hash = ? WHERE email = ?", (digest, email))
    subprocess.run(["/usr/sbin/sendmail", "-t"], input=f"To: {email}\n\n{token}".encode(),
                   check=True, timeout=10)


@app.route("/reset/request", methods=["POST"])
def request_reset():
    email = request.form.get("email", "")
    if "\n" in email or "\r" in email or "@" not in email:
        abort(400)
    issue_token(email)
    return jsonify({"status": "sent"})


@app.route("/reset/confirm", methods=["POST"])
def confirm():
    email = request.form.get("email", "")
    supplied = hashlib.sha256(request.form.get("token", "").encode()).hexdigest()
    with sqlite3.connect(DB) as conn:
        row = conn.execute("SELECT reset_hash FROM users WHERE email = ?", (email,)).fetchone()
    if row is None or not hmac.compare_digest(row[0] or "", supplied):
        abort(403)
    return jsonify({"status": "ok"})
