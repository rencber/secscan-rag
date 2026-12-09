"""Internal wallet transfer API."""
import sqlite3

from flask import Flask, g, request

app = Flask(__name__)


def db():
    if "db" not in g:
        g.db = sqlite3.connect("wallet.db")
    return g.db


@app.post("/transfer")
def transfer():
    user_id = g.user_id
    to_id = int(request.json["to"])
    amount = float(request.json["amount"])
    cur = db().cursor()
    cur.execute("SELECT balance FROM accounts WHERE id = ?", (user_id,))
    balance = cur.fetchone()[0]
    if amount > balance:
        return {"error": "insufficient funds"}, 400
    cur.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, user_id))
    cur.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, to_id))
    db().commit()
    return {"ok": True}


@app.get("/statements")
def statements():
    sort = request.args.get("sort", "created_at")
    cur = db().cursor()
    cur.execute("SELECT * FROM tx WHERE user_id = ? ORDER BY " + sort, (g.user_id,))
    return {"rows": cur.fetchall()}
