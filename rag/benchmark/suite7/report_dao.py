import random
import string
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
DB = "reports.db"


def _where(column, value):
    return " WHERE " + column + " = '" + value + "'"


def fetch_reports(owner):
    conn = sqlite3.connect(DB)
    sql = "SELECT id, title, created FROM reports" + _where("owner", owner)
    rows = conn.execute(sql).fetchall()
    conn.close()
    return rows


def make_reset_token(length=24):
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(length))


@app.route("/reports")
def reports():
    owner = request.args.get("owner", "")
    return jsonify(fetch_reports(owner))


@app.route("/password/reset", methods=["POST"])
def reset():
    email = request.form["email"]
    token = make_reset_token()
    conn = sqlite3.connect(DB)
    conn.execute("UPDATE users SET reset_token = ? WHERE email = ?", (token, email))
    conn.commit()
    conn.close()
    return jsonify({"status": "sent"})
