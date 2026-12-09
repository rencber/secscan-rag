import hmac
import os
import sqlite3
import subprocess

import yaml
from flask import Flask, request, jsonify, abort

app = Flask(__name__)
EXPORT_ROOT = "/srv/exports"
LABEL_CHARS = set("abcdefghijklmnopqrstuvwxyz0123456789-_")


def _profile_from(body):
    return yaml.safe_load(body)


def _label(profile):
    label = f"{profile.get('owner', 'anon')}-{profile.get('title', 'report')}".lower()
    if len(label) > 64 or not set(label) <= LABEL_CHARS:
        abort(400)
    return label


@app.route("/v2/exports", methods=["POST"])
def create_export():
    token = request.headers.get("X-Export-Token", "")
    if not hmac.compare_digest(token.encode(), os.environ["EXPORT_TOKEN"].encode()):
        abort(403)
    profile = _profile_from(request.get_data(as_text=True))
    if not isinstance(profile, dict):
        abort(400)
    label = _label(profile)
    with sqlite3.connect(os.path.join(EXPORT_ROOT, "exports.db")) as conn:
        conn.execute("INSERT INTO exports(label, owner) VALUES (?, ?)", (label, str(profile.get("owner"))))
    out = os.path.join(EXPORT_ROOT, "out", label + ".tgz")
    proc = subprocess.run(["tar", "czf", out, "-C", EXPORT_ROOT, "data"],
                          capture_output=True, text=True, timeout=120)
    return jsonify(status="ok" if proc.returncode == 0 else "failed")
