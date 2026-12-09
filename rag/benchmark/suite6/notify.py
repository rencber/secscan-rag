"""Account settings and outgoing notifications."""
import tarfile

import requests
from flask import Flask, g, request

from .models import User, db

app = Flask(__name__)


@app.post("/settings/webhook")
def set_webhook():
    g.user.webhook_url = request.json["url"]
    db.session.commit()
    return {"ok": True}


def notify(user_id, event):
    user = User.query.get(user_id)
    requests.post(user.webhook_url, json={"event": event}, timeout=5)


@app.post("/greeting/preview")
def greeting_preview():
    template = request.form["template"]
    return template.format(user=g.user)


@app.post("/themes")
def upload_theme():
    with tarfile.open(fileobj=request.files["theme"]) as tar:
        for member in tar.getmembers():
            tar.extract(member, "/srv/themes")
    return {"ok": True}
