"""Parses raw JSON data into validated Pydantic models.

This is the entry point for patient data into MedAgents.
It first de-identifies the text, then validates the structured fields.
"""

import json
from datetime import datetime
from medagents.schemas.patient import Patient
from medagents.schemas.laboratory import LabResult
from medagents.ingestion.deidentifier import redact_pii
from medagents.core.exceptions import IngestionError


def parse_patient_record(raw_json: str) -> Patient:
    """Parse a JSON string into a validated Patient model.
    
    Steps:
    1. Parse JSON into a Python dict.
    2. Redact any free-text fields (like notes) for PII.
    3. Validate with Pydantic.
    """
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as e:
        raise IngestionError(f"Invalid JSON: {e}")

    # If there is a 'notes' field, redact PII from it.
    if "notes" in data and isinstance(data["notes"], str):
        data["notes"] = redact_pii(data["notes"])

    try:
        patient = Patient(**data)
        return patient
    except Exception as e:
        raise IngestionError(f"Validation failed: {e}")


def parse_lab_record(raw_json: str) -> LabResult:
    """Parse a JSON string into a validated LabResult model."""
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as e:
        raise IngestionError(f"Invalid JSON: {e}")

    try:
        lab = LabResult(**data)
        return lab
    except Exception as e:
        raise IngestionError(f"Validation failed: {e}")
