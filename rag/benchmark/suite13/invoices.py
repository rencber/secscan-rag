import os
import sqlite3
from flask import Flask, request, send_file, g, abort
from flask_login import login_required, current_user

app = Flask(__name__)
EXPORT_ROOT = "/srv/billing/exports"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect("/srv/billing/billing.db")
    return g.db


def build_filter(params):
    clauses = ["tenant_id = ?"]
    for key in ("status", "customer"):
        if params.get(key):
            clauses.append("{} = '{}'".format(key, params[key]))
    return " AND ".join(clauses)


@app.route("/invoices")
@login_required
def list_invoices():
    criteria = {"status": request.args.get("status"), "customer": request.args.get("customer")}
    where = build_filter(criteria)
    sql = "SELECT id, total, status FROM invoices WHERE " + where
    rows = get_db().execute(sql, (current_user.tenant_id,)).fetchall()
    return {"items": [list(r) for r in rows]}


@app.route("/invoices/export")
@login_required
def download_export():
    name = request.args.get("file", "")
    if not name.endswith(".csv"):
        abort(400)
    return send_file(os.path.join(EXPORT_ROOT, name), as_attachment=True)
