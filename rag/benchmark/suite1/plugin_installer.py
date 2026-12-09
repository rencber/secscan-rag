"""Plugin marketplace backend: installs uploaded plugin archives."""
import os
import subprocess
import tarfile
import tempfile

from flask import Flask, jsonify, request

app = Flask(__name__)
PLUGIN_ROOT = "/opt/app/plugins"


@app.post("/plugins/install")
def install_plugin():
    upload = request.files["archive"]
    tmp = tempfile.mkdtemp()
    path = os.path.join(tmp, "plugin.tar.gz")
    upload.save(path)
    with tarfile.open(path) as tar:
        tar.extractall(PLUGIN_ROOT)
    return jsonify(ok=True)


@app.post("/plugins/clone")
def clone_plugin():
    repo = request.json["repo_url"]
    name = request.json["name"]
    dest = os.path.join(PLUGIN_ROOT, name)
    subprocess.run(["git", "clone", repo, dest], check=True, timeout=60)
    return jsonify(ok=True, dest=dest)


@app.get("/plugins/<name>/readme")
def readme(name):
    with open(os.path.join(PLUGIN_ROOT, name, "README.md")) as f:
        return f.read()
