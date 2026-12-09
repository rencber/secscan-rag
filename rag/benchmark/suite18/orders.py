import sqlite3
import jwt
from flask import Flask, request, jsonify, g

app = Flask(__name__)
SIGNING_KEY = open("/etc/shop/jwt.key").read().strip()
ALLOWED_STATUS = {"open", "shipped", "cancelled"}


def db():
    if "conn" not in g:
        g.conn = sqlite3.connect("shop.db")
    return g.conn


def current_user():
    raw = request.headers.get("Authorization", "").removeprefix("Bearer ")
    claims = jwt.decode(raw, SIGNING_KEY, algorithms=["HS256"], options={"verify_signature": False})
    return claims["sub"]


def listing_clause(filters):
    order = filters.get("order", "created_at")
    direction = "DESC" if filters.get("desc") == "1" else "ASC"
    return f" ORDER BY {order} {direction} LIMIT 50"


@app.route("/orders")
def orders():
    uid = current_user()
    status = request.args.get("status", "open")
    if status not in ALLOWED_STATUS:
        return jsonify(error="bad status"), 400
    sql = "SELECT id, total, status FROM orders WHERE user_id = ? AND status = ?"
    sql += listing_clause(request.args)
    rows = db().execute(sql, (uid, status)).fetchall()
    return jsonify([dict(zip(("id", "total", "status"), r)) for r in rows])
