"""Custom report builder: users upload a YAML report definition."""
import yaml
from flask import Flask, request
from jinja2 import Environment

app = Flask(__name__)
env = Environment()


@app.post("/reports/preview")
def preview():
    spec = yaml.load(request.files["definition"].read(), Loader=yaml.Loader)
    title = spec.get("title", "Report")
    tmpl = env.from_string("<h1>" + title + "</h1>{% for r in rows %}<p>{{ r }}</p>{% endfor %}")
    return tmpl.render(rows=spec.get("rows", []))


@app.post("/reports/save")
def save():
    name = request.form["name"]
    body = request.form["body"]
    with open(f"/var/reports/{name}.html", "w") as f:
        f.write(body)
    return {"saved": name}
