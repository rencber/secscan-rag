"""Shared helpers: Ollama client, knowledge chunking, vector index.

Only depends on numpy and the Python standard library. Talks to a local
Ollama server (default http://localhost:11434), never to the internet.
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.request
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
KNOWLEDGE_DIR = ROOT / "knowledge"
INDEX_DIR = ROOT / "index"

OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
if not OLLAMA_HOST.startswith("http"):
    OLLAMA_HOST = "http://" + OLLAMA_HOST
LLM_MODEL = os.environ.get("SECSCAN_LLM", "qwen2.5:3b")
EMBED_MODEL = os.environ.get("SECSCAN_EMBED", "nomic-embed-text")


# --------------------------------------------------------------------------- Ollama
def _post(path: str, payload: dict, timeout: int = 600) -> dict:
    req = urllib.request.Request(
        OLLAMA_HOST + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError:
        raise
    except urllib.error.URLError as e:
        if isinstance(e.reason, TimeoutError):
            raise TimeoutError(str(e))
        raise SystemExit(
            f"[!] Ollama'ya ulasilamadi ({OLLAMA_HOST}): {e}\n"
            "    'ollama serve' calisiyor mu? Modeller indirildi mi? (ollama list)"
        )


def embed(texts: list[str], prefix: str) -> np.ndarray:
    """Embed texts with Ollama. nomic-embed-text expects task prefixes."""
    out = []
    for i in range(0, len(texts), 16):
        batch = [f"{prefix}: {t}" for t in texts[i : i + 16]]
        for attempt in range(3):   # Ollama can return a transient 500 under memory pressure
            try:
                out.extend(_post("/api/embed", {"model": EMBED_MODEL, "input": batch}, timeout=120)["embeddings"])
                break
            except (TimeoutError, OSError, KeyError) as e:
                if attempt == 2:
                    raise
                print(f"    [!] embedding cagrisi basarisiz ({type(e).__name__}), {2 * (attempt + 1)} sn sonra tekrar")
                time.sleep(2 * (attempt + 1))
    v = np.asarray(out, dtype=np.float32)
    return v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)


CHAT_TIMEOUT = int(os.environ.get("SECSCAN_TIMEOUT", "240"))


def chat(system: str, user: str, json_mode: bool = True) -> str:
    """One LLM call. Output length is capped so a small model cannot loop forever
    in JSON mode. Ollama returns HTTP 500 when the model breaks the JSON grammar
    mid-answer, so after two JSON-mode failures the last try asks for JSON in plain
    text mode (the caller extracts the {...}). If everything fails it returns ""
    (not "{}") so the caller can tell "model said safe" from "model never answered"."""
    tries = [(7, json_mode), (11, json_mode), (13, False)]
    for attempt, (seed, use_json) in enumerate(tries):
        content = user if use_json or not json_mode else user + "\n\nAnswer with ONE JSON object only, no other text."
        payload = {
            "model": LLM_MODEL,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": content}],
            "stream": False,
            "options": {"temperature": 0, "num_ctx": 8192, "num_predict": 700, "seed": seed},
        }
        if use_json:
            payload["format"] = "json"
        try:
            return _post("/api/chat", payload, timeout=CHAT_TIMEOUT)["message"]["content"]
        except (TimeoutError, OSError, KeyError, json.JSONDecodeError) as e:
            last = attempt == len(tries) - 1
            print(f"    [!] LLM cagrisi basarisiz ({type(e).__name__}), "
                  f"{'atlaniyor' if last else 'serbest metin modunda tekrar' if attempt == 1 else 'tekrar deneniyor'}")
            time.sleep(2 * (attempt + 1))
    return ""


# --------------------------------------------------------------------------- knowledge
def chunk_markdown(path: Path) -> list[dict]:
    """Split a knowledge file on '## ' headings; each section is one chunk."""
    text = path.read_text(encoding="utf-8")
    doc_title = text.splitlines()[0].lstrip("# ").strip() if text else path.stem
    parts = re.split(r"(?m)^## ", text)
    chunks = []
    for part in parts[1:]:
        heading = part.splitlines()[0].strip()
        body = "## " + part.strip()
        cwe = re.findall(r"CWE-\d+", heading)
        chunks.append({"source": path.name, "doc": doc_title, "heading": heading, "cwe": cwe, "text": body})
    if not chunks and text.strip():
        chunks.append({"source": path.name, "doc": doc_title, "heading": doc_title, "cwe": [], "text": text})
    return chunks


def load_index() -> tuple[list[dict], np.ndarray]:
    meta_p, vec_p = INDEX_DIR / "chunks.json", INDEX_DIR / "vectors.npy"
    if not meta_p.exists() or not vec_p.exists():
        raise SystemExit("[!] Index yok. Once calistirin: python build_index.py")
    info = json.loads(meta_p.read_text(encoding="utf-8"))
    if info["embed_model"] != EMBED_MODEL:
        raise SystemExit(f"[!] Index {info['embed_model']} ile olusturulmus, simdi {EMBED_MODEL} seciliyor. build_index.py'yi tekrar calistirin.")
    return info["chunks"], np.load(vec_p)


def retrieve(query: str, chunks: list[dict], vectors: np.ndarray, k: int = 4) -> list[dict]:
    q = embed([query], "search_query")[0]
    scores = vectors @ q
    top = np.argsort(-scores)[:k]
    return [dict(chunks[i], score=float(scores[i])) for i in top]
