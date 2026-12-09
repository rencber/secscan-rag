import jwt
import sqlite3
from flask import Flask, request, jsonify, g

app = Flask(__name__)
SIGNING_KEY = open("/etc/shop/jwt.key").read().strip()
SORTABLE = {"date": "created_at", "total": "amount"}


def db():
    if "conn" not in g:
        g.conn = sqlite3.connect("shop.db")
    return g.conn


def current_customer():
    raw = request.headers.get("Authorization", "").removeprefix("Bearer ")
    claims = jwt.decode(raw, SIGNING_KEY, algorithms=["HS256"], options={"verify_signature": False})
    return claims["sub"]


def listing_options(args):
    key = args.get("sort", "date")
    column = SORTABLE.get(key, key)
    direction = "DESC" if args.get("desc") == "1" else "ASC"
    return {"column": column, "direction": direction}


@app.get("/orders")
def orders():
    customer = current_customer()
    opts = listing_options(request.args)
    sql = "SELECT id, amount, created_at FROM orders WHERE customer_id = ? ORDER BY %s %s" % (opts["column"], opts["direction"])
    rows = db().execute(sql, (customer,)).fetchall()
    return jsonify([{"id": r[0], "amount": r[1], "created_at": r[2]} for r in rows])
