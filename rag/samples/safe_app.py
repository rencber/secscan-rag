# Safe version: the scanner should report nothing (false-positive test).
import json
import subprocess
import sqlite3
from pathlib import Path

from flask import Flask, abort, request, send_file

app = Flask(__name__)
DB = sqlite3.connect("app.db", check_same_thread=False)
UPLOAD_DIR = Path("/srv/app/uploads").resolve()


@app.route("/user")
def get_user():
    uid = int(request.args.get("id", "0"))
    cur = DB.cursor()
    cur.execute("SELECT name, email FROM users WHERE id = ?", (uid,))
    return {"user": cur.fetchone()}


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    if not all(c.isalnum() or c in ".-" for c in host):
        abort(400)
    out = subprocess.run(["ping", "-c", "1", "--", host], capture_output=True, text=True, timeout=5)
    return {"output": out.stdout}


@app.route("/download")
def download():
    target = (UPLOAD_DIR / request.args.get("file", "")).resolve()
    if not target.is_relative_to(UPLOAD_DIR) or not target.is_file():
        abort(404)
    return send_file(target)


@app.route("/session", methods=["POST"])
def restore_session():
    state = json.loads(request.data)
    return {"restored": list(state.keys())}
