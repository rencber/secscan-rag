import csv
import io
import sqlite3
from flask import Flask, request, g, Response, abort

app = Flask(__name__)
ALLOWED_STATUS = {"paid", "open", "void"}


def db():
    if "conn" not in g:
        g.conn = sqlite3.connect("billing.db")
    return g.conn


@app.route("/invoices/export")
def export_invoices():
    status = request.args.get("status", "open")
    if status not in ALLOWED_STATUS:
        abort(400)
    order = request.args.get("sort", "issued_at")
    direction = "DESC" if request.args.get("desc") else "ASC"
    sql = "SELECT id, customer, amount, issued_at FROM invoices WHERE status = ?"
    sql += f" ORDER BY {order} {direction}"
    rows = db().execute(sql, (status,)).fetchall()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["id", "customer", "amount", "issued_at"])
    writer.writerows(rows)
    return Response(buf.getvalue(), mimetype="text/csv")
