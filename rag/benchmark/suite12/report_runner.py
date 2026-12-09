import os
import subprocess

import yaml
from flask import Flask, abort, jsonify, request, send_from_directory
from werkzeug.utils import secure_filename

from .auth import admin_required

REPORT_DIR = "/srv/app/reports"
ALLOWED_TABLES = {"orders", "customers", "invoices"}

app = Flask(__name__)


@app.post("/admin/reports/run")
@admin_required
def run_report():
    cfg = yaml.safe_load(request.get_data(as_text=True)) or {}
    tables = [t for t in cfg.get("tables", []) if t in ALLOWED_TABLES]
    if not tables:
        abort(400)
    out_name = (secure_filename(str(cfg.get("name", ""))) or "report") + ".csv"
    args = ["/usr/local/bin/export-csv", "--out", os.path.join(REPORT_DIR, out_name)]
    for t in tables:
        args += ["--table", t]
    subprocess.run(args, check=True, timeout=120)
    return jsonify(file=out_name)


@app.get("/admin/reports/<path:name>")
@admin_required
def download_report(name):
    return send_from_directory(REPORT_DIR, secure_filename(name), as_attachment=True)
