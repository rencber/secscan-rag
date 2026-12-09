from fastapi import FastAPI, Depends, HTTPException, Query
from pydantic import BaseModel
import sqlite3

app = FastAPI()
DB_PATH = "shop.db"


class Listing(BaseModel):
    status: str = "open"
    sort: str = "created_at"
    direction: str = "desc"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def current_user(token: str = Query(...)) -> int:
    row = get_conn().execute("SELECT user_id FROM sessions WHERE token = ?", (token,)).fetchone()
    if row is None:
        raise HTTPException(status_code=401)
    return row["user_id"]


def build_listing_sql(opts: Listing) -> str:
    order = f"{opts.sort} {'ASC' if opts.direction == 'asc' else 'DESC'}"
    return "SELECT id, total, status FROM orders WHERE user_id = ? AND status = ? ORDER BY " + order


@app.get("/orders")
def list_orders(opts: Listing = Depends(), uid: int = Depends(current_user)):
    rows = get_conn().execute(build_listing_sql(opts), (uid, opts.status)).fetchall()
    return [dict(r) for r in rows]


@app.get("/orders/{order_id}")
def get_order(order_id: int, uid: int = Depends(current_user)):
    row = get_conn().execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404)
    return dict(row)
