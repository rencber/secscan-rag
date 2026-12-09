import os

from flask import Flask, abort, jsonify, request, send_file
from flask_login import current_user, login_required
from sqlalchemy import create_engine, text

app = Flask(__name__)
engine = create_engine(os.environ["DATABASE_URL"], pool_pre_ping=True)
EXPORT_DIR = "/srv/billing/exports"


@app.route("/api/invoices")
@login_required
def list_invoices():
    sort = request.args.get("sort", "created_at")
    direction = "DESC" if request.args.get("desc") == "1" else "ASC"
    sql = text(
        "SELECT id, number, total_cents, status, created_at FROM invoices "
        "WHERE account_id = :acct ORDER BY " + sort + " " + direction + " LIMIT 100"
    )
    with engine.connect() as conn:
        rows = conn.execute(sql, {"acct": current_user.account_id}).mappings().all()
    return jsonify([dict(r) for r in rows])


@app.route("/api/invoices/export/<path:name>")
@login_required
def download_export(name):
    account_dir = os.path.join(EXPORT_DIR, str(current_user.account_id))
    full = os.path.join(account_dir, name)
    if not os.path.isfile(full):
        abort(404)
    return send_file(full, as_attachment=True)


@app.route("/api/invoices/<int:invoice_id>")
@login_required
def get_invoice(invoice_id):
    sql = text("SELECT id, number, total_cents, status FROM invoices WHERE id = :id AND account_id = :acct")
    with engine.connect() as conn:
        row = conn.execute(sql, {"id": invoice_id, "acct": current_user.account_id}).mappings().first()
    if row is None:
        abort(404)
    return jsonify(dict(row))
