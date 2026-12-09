"""Reviewed: no known vulnerabilities (false-positive control: looks dangerous, is not)."""
import re
import subprocess

from flask import Flask, abort, request

app = Flask(__name__)
NAME = re.compile(r"[A-Za-z0-9_-]{1,64}\.(png|jpg)")


@app.get("/convert")
def convert():
    name = request.args["name"]
    if not NAME.fullmatch(name):
        abort(400)
    out = subprocess.run(["convert", "--", f"/srv/in/{name}", "/srv/out/thumb.png"], capture_output=True)
    return {"rc": out.returncode}
