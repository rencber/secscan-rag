# Intentionally vulnerable demo app for testing the scanner. DO NOT DEPLOY.
import os
import pickle
import sqlite3

from flask import Flask, request, send_file

app = Flask(__name__)
DB = sqlite3.connect("app.db", check_same_thread=False)
UPLOAD_DIR = "/srv/app/uploads"


@app.route("/user")
def get_user():
    uid = request.args.get("id")
    cur = DB.cursor()
    cur.execute(f"SELECT name, email FROM users WHERE id = {uid}")
    return {"user": cur.fetchone()}


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    out = os.popen("ping -c 1 " + host).read()
    return {"output": out}


@app.route("/download")
def download():
    name = request.args.get("file")
    return send_file(os.path.join(UPLOAD_DIR, name))


@app.route("/session", methods=["POST"])
def restore_session():
    state = pickle.loads(request.data)
    return {"restored": list(state.keys())}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
