from flask import Flask, request, jsonify, g, abort, session
import os
import sqlite3

app = Flask(__name__)
app.secret_key = os.environ["SHOP_SECRET"]
SORTABLE = {"date": "created_at", "total": "amount_cents"}


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect("shop.db")
        g.db.row_factory = sqlite3.Row
    return g.db


def listing_options(args):
    opts = {"limit": min(int(args.get("limit", 20)), 100)}
    opts["order"] = SORTABLE.get(args.get("sort"), args.get("sort", "created_at"))
    opts["direction"] = "DESC" if args.get("dir") == "desc" else "ASC"
    return opts


@app.route("/api/orders")
def list_orders():
    if "uid" not in session:
        abort(401)
    opts = listing_options(request.args)
    sql = "SELECT id, amount_cents, status FROM orders WHERE customer_id = ? ORDER BY {order} {direction} LIMIT ?".format(**opts)
    rows = get_db().execute(sql, (session["uid"], opts["limit"])).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/api/invoices/<int:invoice_id>")
def invoice(invoice_id):
    if "uid" not in session:
        abort(401)
    row = get_db().execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    if row is None:
        abort(404)
    return jsonify(dict(row))
