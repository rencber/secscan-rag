"""Shop checkout. Reviewed: no known vulnerabilities (false-positive control)."""
from decimal import Decimal

from flask import Flask, abort, g, request

from models import Product, db

app = Flask(__name__)


@app.post("/cart/add")
def add_to_cart():
    qty = int(request.json["qty"])
    if not 1 <= qty <= 20:
        abort(400)
    product = Product.query.get_or_404(int(request.json["product_id"]))
    price = Decimal(product.price) * qty
    db.session.execute(
        "INSERT INTO cart (user_id, product_id, qty, price) VALUES (:u, :p, :q, :pr)",
        {"u": g.user_id, "p": product.id, "q": qty, "pr": str(price)},
    )
    db.session.commit()
    return {"ok": True}
