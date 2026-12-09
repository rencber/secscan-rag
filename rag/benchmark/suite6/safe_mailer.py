"""Reviewed: no known vulnerabilities (false-positive control)."""
import tarfile
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

env = Environment(loader=FileSystemLoader("/srv/mail"), autoescape=select_autoescape(["html"]))
THEMES = Path("/srv/themes").resolve()


def render_invite(inviter_name, team_name):
    return env.get_template("invite.html").render(inviter=inviter_name, team=team_name)


def install_theme(fileobj):
    with tarfile.open(fileobj=fileobj) as tar:
        tar.extractall(THEMES, filter="data")
