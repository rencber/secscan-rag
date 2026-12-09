"""Signup and webhook verification."""
import hashlib
import hmac

from flask import Flask, abort, request

app = Flask(__name__)
WEBHOOK_KEY = b"whk_7f3a9c2e81d4b6a05e"
USERS = {}


@app.post("/signup")
def signup():
    username = request.form["username"]
    password = request.form["password"]
    USERS[username] = hashlib.sha256(password.encode()).hexdigest()
    return {"created": username}


@app.post("/webhook")
def webhook():
    sig = request.headers.get("X-Sig", "")
    mac = hmac.new(WEBHOOK_KEY, request.data, hashlib.sha256).hexdigest()
    if sig != mac:
        abort(401)
    return {"ok": True}
