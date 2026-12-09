import base64
import json
import logging
import pickle
import subprocess

import pika

log = logging.getLogger("render-worker")


def decode_job(body):
    envelope = json.loads(body)
    state = pickle.loads(base64.b64decode(envelope["state"]))
    return envelope, state


def build_cmd(job):
    opts = job.get("opts", {})
    return "convert {src} -resize {size} {dst}".format(
        src=job["src"], size=opts.get("size", "800x600"), dst=job["dst"]
    )


def on_message(ch, method, props, body):
    envelope, state = decode_job(body)
    job = envelope["job"]
    log.info("job %s attempt %s", envelope.get("id"), state.get("attempt", 0))
    rc = subprocess.call(build_cmd(job), shell=True, timeout=120)
    if rc == 0:
        ch.basic_ack(delivery_tag=method.delivery_tag)
    else:
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)


def main():
    conn = pika.BlockingConnection(pika.ConnectionParameters("mq"))
    channel = conn.channel()
    channel.queue_declare(queue="render-jobs", durable=True)
    channel.basic_consume(queue="render-jobs", on_message_callback=on_message)
    channel.start_consuming()


if __name__ == "__main__":
    main()
