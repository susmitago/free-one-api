"""Utility functions for key generation."""

import random
import string


def generate_api_key() -> str:
    """Generate API key which starts with `sk-foa`, 51 chars in total.
    """
    result = "sk-foa" + "".join(
        [random.choice(string.ascii_letters + string.digits) for _ in range(45)]
    )

    return result


def mask_api_key(raw: str) -> str:
    """Hide the middle of a key so that it can be shown in logs and error messages.

    A key too short to keep both ends apart is hidden completely.
    """
    if len(raw) <= 16:
        return "*" * len(raw)

    prefix = raw[:8]
    suffix = raw[-4:]
    return prefix + "*" * max(51 - len(prefix) - len(suffix), 3) + suffix
