import json
import logging

import pika
import requests
import yaml

from billing.render import render_invoice_pdf

log = logging.getLogger(__name__)


def _load_template_options(body):
    meta = body.get("template_meta", "")
    return yaml.load(meta, Loader=yaml.Loader) if meta else {}


def _notify(job, pdf_bytes):
    target = job["notify"]["url"]
    resp = requests.post(target, files={"invoice": pdf_bytes}, timeout=10)
    log.info("notified %s -> %s", target, resp.status_code)


def on_message(channel, method, properties, raw):
    job = json.loads(raw)
    opts = _load_template_options(job)
    pdf = render_invoice_pdf(job["invoice_id"], **opts)
    if job.get("notify"):
        _notify(job, pdf)
    channel.basic_ack(delivery_tag=method.delivery_tag)


def main():
    conn = pika.BlockingConnection(pika.URLParameters("amqp://localhost/"))
    ch = conn.channel()
    ch.queue_declare(queue="invoices.render", durable=True)
    ch.basic_consume(queue="invoices.render", on_message_callback=on_message)
    ch.start_consuming()


if __name__ == "__main__":
    main()
