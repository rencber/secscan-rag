"""Catalog HTTP API."""
import os

import pandas as pd
from flask import Flask, abort, g, request, send_file

from .catalog_repo import product_by_id, search_products
from .models import Document

app = Flask(__name__)
EXPORTS = "/srv/exports"


@app.get("/search")
def search():
    return {"items": search_products(request.args.get("q", ""), int(request.args.get("page", 0)))}


@app.get("/exports/<path:name>")
def download_export(name):
    if ".." in name:
        abort(400)
    return send_file(os.path.join(EXPORTS, name))


@app.post("/imports/prices")
def import_prices():
    df = pd.read_pickle(request.files["sheet"])
    return {"rows": len(df)}


@app.get("/docs/<int:doc_id>")
def get_doc(doc_id):
    doc = Document.query.get_or_404(doc_id)
    if doc.owner_id != g.user.id and not g.user.is_admin:
        abort(403)
    return doc.to_dict()


@app.put("/docs/<int:doc_id>")
def update_doc(doc_id):
    doc = Document.query.get_or_404(doc_id)
    doc.body = request.json["body"]
    doc.save()
    return doc.to_dict()
