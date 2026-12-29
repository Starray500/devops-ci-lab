"""Short codes and URL checks."""

import hashlib
import os
import string
from urllib.parse import urlsplit

ALPHABET = string.ascii_letters + string.digits


def make_code(url: str, length: int = 7) -> str:
    """Return a stable short code for a URL."""
    number = int.from_bytes(hashlib.sha256(url.encode()).digest())
    chars = []
    for _ in range(length):
        number, index = divmod(number, len(ALPHABET))
        chars.append(ALPHABET[index])
    return "".join(chars)


def is_valid_url(url: str) -> bool:
    """Accept only absolute http(s) URLs with a host."""
    parts = urlsplit(url)
    return parts.scheme in {"http", "https"} and bool(parts.hostname)
