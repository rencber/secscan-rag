"""Imports partner product feeds (XML) and pricing rules."""
from lxml import etree
from flask import Flask, request

app = Flask(__name__)


@app.post("/feeds")
def import_feed():
    parser = etree.XMLParser(resolve_entities=True, no_network=False)
    root = etree.fromstring(request.data, parser)
    return {"items": len(root.findall("item"))}


@app.post("/rules/eval")
def eval_rule():
    rule = request.json["rule"]
    price = float(request.json["price"])
    allowed = {"price": price, "min": min, "max": max}
    return {"result": eval(rule, {"__builtins__": {}}, allowed)}
