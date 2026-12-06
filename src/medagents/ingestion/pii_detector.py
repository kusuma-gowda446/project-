"""Detects Personally Identifiable Information (PII) in raw text.

We use regular expressions (regex) to find common Indian PII patterns.
This is a basic first line of defense.
"""

import re
from dataclasses import dataclass


@dataclass
class PIIMatch:
    pii_type: str
    value: str
    start_index: int
    end_index: int


def detect_pii(text: str) -> list[PIIMatch]:
    """Scan text for phone numbers and Aadhaar numbers."""
    matches = []

    # 1. Aadhaar Number: 12 digits, sometimes spaced (e.g., 1234 5678 9012)
    aadhaar_pattern = r"\b\d{4}\s?\d{4}\s?\d{4}\b"

    # 2. Indian Phone Number: 10 digits starting with 6-9, optional +91
    phone_pattern = r"\b(?:\+91[\-\s]?)?[6-9]\d{9}\b"

    # Find Aadhaar
    for m in re.finditer(aadhaar_pattern, text):
        matches.append(PIIMatch("AADHAAR", m.group(), m.start(), m.end()))

    # Find Phone
    for m in re.finditer(phone_pattern, text):
        matches.append(PIIMatch("PHONE", m.group(), m.start(), m.end()))

    return matches
