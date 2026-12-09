"""Reviewed: no known vulnerabilities (false-positive control: same shapes, done right)."""
import os

from flask import Flask, abort, g, request, send_file
from sqlalchemy import bindparam, text

from .db import engine
from .models import Document

app = Flask(__name__)
EXPORTS = "/srv/exports"


def search_products(term):
    sql = text("SELECT id, name FROM products WHERE name ILIKE :pat").bindparams(bindparam("pat"))
    with engine.connect() as conn:
        return [dict(r._mapping) for r in conn.execute(sql, {"pat": f"%{term}%"})]


@app.get("/exports/<path:name>")
def download_export(name):
    full = os.path.realpath(os.path.join(EXPORTS, name))
    if os.path.commonpath([full, EXPORTS]) != EXPORTS:
        abort(400)
    return send_file(full)


@app.put("/docs/<int:doc_id>")
def update_doc(doc_id):
    doc = Document.query.get_or_404(doc_id)
    if doc.owner_id != g.user.id:
        abort(403)
    doc.body = request.json["body"]
    doc.save()
    return doc.to_dict()
