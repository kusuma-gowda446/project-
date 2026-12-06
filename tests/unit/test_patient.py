"""Unit tests for the Patient Pydantic model."""

import pytest
from pydantic import ValidationError
from medagents.schemas.patient import Patient, Sex

def test_valid_patient() -> None:
    p = Patient(patient_id="P-100", age_years=30, sex="M")
    assert p.age_years == 30
    assert p.sex == Sex.MALE

def test_negative_age_rejected() -> None:
    with pytest.raises(ValidationError):
        Patient(patient_id="P-101", age_years=-1, sex="F")

def test_invalid_sex_rejected() -> None:
    with pytest.raises(ValidationError):
        Patient(patient_id="P-102", age_years=40, sex="Unknown")

def test_invalid_id_format_rejected() -> None:
    with pytest.raises(ValidationError):
        Patient(patient_id="12345", age_years=25, sex="F")
