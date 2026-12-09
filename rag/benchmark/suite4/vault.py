"""Encrypts customer notes at rest."""
import os
import random

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

KEY = os.environ["NOTES_KEY"].encode()[:32]
IV = b"\x00" * 16


def seal_note(text: str) -> bytes:
    cipher = AES.new(KEY, AES.MODE_ECB)
    return cipher.encrypt(pad(text.encode(), 16))


def seal_attachment(blob: bytes) -> bytes:
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    return cipher.encrypt(pad(blob, 16))


def share_link_id() -> str:
    return "%016x" % random.getrandbits(64)
