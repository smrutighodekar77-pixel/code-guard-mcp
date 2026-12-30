"""Find random-looking strings, which are often keys or tokens."""
import math
import re
from collections import Counter

# A quoted run of 20 or more key-like characters
CANDIDATE = re.compile(r"""['"]([A-Za-z0-9+/=_\-]{20,})['"]""")
THRESHOLD = 3.8  # bits per character


def entropy(text: str) -> float:
    """Shannon entropy: higher means the characters are more varied."""
    total = len(text)
    return -sum(n / total * math.log2(n / total) for n in Counter(text).values())


def has_random_string(line: str) -> bool:
    for value in CANDIDATE.findall(line):
        mixed = any(c.isdigit() for c in value) and any(c.isalpha() for c in value)
        if mixed and entropy(value) >= THRESHOLD:
            return True
    return False