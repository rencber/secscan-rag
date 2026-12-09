"""Data access layer for the catalog. Called by catalog_api.py."""
from sqlalchemy import text

from .db import engine

PAGE = 50


def _rows(result):
    return [dict(r._mapping) for r in result]


def search_products(term, page=0):
    sql = text(f"SELECT id, name, price FROM products WHERE name ILIKE '%{term}%' LIMIT {PAGE} OFFSET {page * PAGE}")
    with engine.connect() as conn:
        return _rows(conn.execute(sql))


def product_by_id(pid):
    with engine.connect() as conn:
        return _rows(conn.execute(text("SELECT * FROM products WHERE id = :pid"), {"pid": pid}))
