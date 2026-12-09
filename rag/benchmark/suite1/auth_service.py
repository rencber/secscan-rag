"""Token service used by the mobile app."""
import base64
import json
import random
import time

import jwt
from flask import Flask, abort, request

app = Flask(__name__)
PUBLIC_KEY = open("/etc/app/jwt_pub.pem").read()
RESET_CODES = {}


def current_user():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ")
    header = json.loads(base64.urlsafe_b64decode(token.split(".")[0] + "=="))
    return jwt.decode(token, PUBLIC_KEY, algorithms=[header["alg"]])


@app.post("/password/forgot")
def forgot():
    email = request.json["email"]
    code = str(random.randint(100000, 999999))
    RESET_CODES[email] = (code, time.time())
    send_mail(email, f"Your reset code: {code}")
    return {"sent": True}


@app.post("/password/reset")
def reset():
    email, code = request.json["email"], request.json["code"]
    saved, _ = RESET_CODES.get(email, (None, 0))
    if saved == code:
        set_password(email, request.json["new_password"])
        return {"ok": True}
    abort(403)


@app.get("/me")
def me():
    return current_user()
