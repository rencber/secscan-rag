"""ML model hosting: users upload fine-tuned checkpoints."""
import os
import tempfile

import torch
from flask import Flask, request

app = Flask(__name__)
MODELS = {}


@app.post("/models/<name>")
def upload_model(name):
    fd, path = tempfile.mkstemp(suffix=".pt")
    with os.fdopen(fd, "wb") as f:
        f.write(request.data)
    MODELS[name] = torch.load(path)
    return {"loaded": name}


@app.post("/models/<name>/predict")
def predict(name):
    x = torch.tensor(request.json["input"])
    return {"y": MODELS[name](x).tolist()}
