"""Removes Personally Identifiable Information (PII) from text.

We use the matches found by `pii_detector.py` and replace the
sensitive values with redaction tags (e.g., [REDACTED_PHONE]).
"""

from medagents.ingestion.pii_detector import detect_pii


def redact_pii(text: str) -> str:
    """Replace all detected PII with redaction tags.
    
    We iterate through the matches in reverse order so that the
    string indices remain valid as we replace text.
    """
    matches = detect_pii(text)
    
    # Sort matches by start_index in descending order (from end to start)
    # This prevents our replacements from shifting the indices of later matches.
    matches.sort(key=lambda m: m.start_index, reverse=True)
    
    redacted_text = text
    for match in matches:
        replacement = f"[REDACTED_{match.pii_type}]"
        redacted_text = (
            redacted_text[:match.start_index] + 
            replacement + 
            redacted_text[match.end_index:]
        )
        
    return redacted_text
