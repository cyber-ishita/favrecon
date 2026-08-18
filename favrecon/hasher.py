import base64
import hashlib

import mmh3


def calculate_mmh3(favicon_bytes: bytes) -> int:
    encoded = base64.encodebytes(favicon_bytes)
    return mmh3.hash(encoded)


def calculate_md5(favicon_bytes: bytes) -> str:
    return hashlib.md5(favicon_bytes).hexdigest()


def calculate_hashes(favicon_bytes: bytes) -> dict:
    return {
        "mmh3": calculate_mmh3(favicon_bytes),
        "md5": calculate_md5(favicon_bytes),
    }
