import io

import requests
import yaml
from flask import Flask, g, jsonify, request
from PIL import Image

from .auth import login_required
from .storage import load_user, save_blob, update_user

app = Flask(__name__)
MAX_BYTES = 4 * 1024 * 1024


@app.post("/api/me/avatar/fetch")
@login_required
def fetch_avatar():
    src = request.json.get("image_url", "")
    if not src.startswith(("http://", "https://")):
        return jsonify(error="unsupported scheme"), 400
    resp = requests.get(src, timeout=5, stream=True)
    data = resp.raw.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        return jsonify(error="too large"), 413
    img = Image.open(io.BytesIO(data))
    img.thumbnail((256, 256))
    out = io.BytesIO()
    img.save(out, format="PNG")
    key = save_blob(f"avatars/{g.user.id}.png", out.getvalue())
    return jsonify(key=key)


@app.post("/api/me/preferences/import")
@login_required
def import_preferences():
    raw = request.get_data(as_text=True)
    prefs = yaml.load(raw, Loader=yaml.Loader)
    user = load_user(g.user.id)
    user.preferences.update(prefs.get("preferences", {}))
    update_user(user)
    return jsonify(ok=True)
