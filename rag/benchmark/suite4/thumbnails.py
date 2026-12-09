"""Thumbnail service. The shell helper is shared by several endpoints."""
import subprocess
from urllib.parse import urlparse

import requests
from flask import Flask, abort, request

app = Flask(__name__)
PARTNER = "https://api.partner.com"


def run(cmd):
    """Run a tool and return its stdout."""
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout


def resize(src, width):
    return run("convert " + src + " -resize " + str(width) + " /srv/thumbs/out.png")


@app.get("/thumb")
def thumb():
    width = int(request.args.get("w", "128"))
    return resize(request.args["src"], width)


@app.get("/partner/fetch")
def partner_fetch():
    url = request.args["url"]
    if not url.startswith(PARTNER):
        abort(403)
    return requests.get(url, timeout=5).text


@app.get("/avatar")
def avatar():
    url = request.args["url"]
    host = urlparse(url).hostname or ""
    if "cdn.example.com" not in host:
        abort(403)
    return requests.get(url, timeout=5).content
