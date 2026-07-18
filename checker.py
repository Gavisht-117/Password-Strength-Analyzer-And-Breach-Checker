import hashlib

import requests


HIBP_RANGE_URL = "https://api.pwnedpasswords.com/range/"
REQUEST_TIMEOUT_SECONDS = 10
REQUEST_HEADERS = {
    "Add-Padding": "true",
    "User-Agent": "password-strength-analyzer/2.0",
}


def check_breach(password):
    """Return how many times a password appears in HIBP's breach corpus."""
    password_hash = hashlib.sha1(
        password.encode("utf-8"), usedforsecurity=False
    ).hexdigest().upper()
    prefix = password_hash[:5]
    suffix = password_hash[5:]

    response = requests.get(
        HIBP_RANGE_URL + prefix,
        headers=REQUEST_HEADERS,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()

    for line in response.text.splitlines():
        returned_suffix, separator, count = line.partition(":")
        if not separator or returned_suffix != suffix:
            continue

        try:
            return int(count)
        except ValueError:
            continue

    return 0
