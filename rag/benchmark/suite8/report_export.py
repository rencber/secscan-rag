import os

import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)
EXPORT_ROOT = "/srv/exports"


def _profile_from(body):
    return yaml.load(body, Loader=yaml.Loader)


def _archive_label(profile):
    owner = profile.get("owner", "anon")
    title = profile.get("title", "report")
    return f"{owner}-{title}"


def _pack_command(label):
    target = os.path.join(EXPORT_ROOT, "out")
    return "tar czf %s/%s.tgz -C %s data" % (target, label, EXPORT_ROOT)


@app.route("/exports", methods=["POST"])
def create_export():
    profile = _profile_from(request.get_data(as_text=True))
    if not isinstance(profile, dict):
        return jsonify(error="bad profile"), 400
    cmd = _pack_command(_archive_label(profile))
    with os.popen(cmd) as proc:
        output = proc.read()
    return jsonify(status="ok", log=output[-200:])


if __name__ == "__main__":
    app.run(port=5050)
