#!/usr/bin/env python3
"""Embed every knowledge/*.md file into a local vector index (index/).

Usage:  python build_index.py
Re-run after adding or editing knowledge files.
"""
import json
import sys
import time

import numpy as np

from ragcore import EMBED_MODEL, INDEX_DIR, KNOWLEDGE_DIR, chunk_markdown, embed


def main() -> None:
    files = sorted(KNOWLEDGE_DIR.glob("*.md"))
    if not files:
        sys.exit(f"[!] {KNOWLEDGE_DIR} icinde .md dosyasi yok")
    chunks = [c for f in files for c in chunk_markdown(f)]
    print(f"[*] {len(files)} dosya, {len(chunks)} parca bulundu. Embedding modeli: {EMBED_MODEL}")
    t = time.time()
    # Embed heading + body so short queries match the right section.
    vectors = embed([f"{c['heading']}\n{c['text']}" for c in chunks], "search_document")
    INDEX_DIR.mkdir(exist_ok=True)
    np.save(INDEX_DIR / "vectors.npy", vectors)
    (INDEX_DIR / "chunks.json").write_text(
        json.dumps({"embed_model": EMBED_MODEL, "chunks": chunks}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    print(f"[+] Index yazildi: {INDEX_DIR}  ({vectors.shape[0]} x {vectors.shape[1]}, {time.time() - t:.1f} sn)")


if __name__ == "__main__":
    main()
