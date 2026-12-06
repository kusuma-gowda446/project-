"""Patient data models for MedAgents.

Defines the core identity and demographic data for a patient.
Pydantic enforces strict validation on all fields.
"""

from datetime import date, datetime
from enum import Enum
from pydantic import BaseModel, Field, field_validator


class Sex(str, Enum):
    """Biological sex for clinical scoring (e.g., reference ranges)."""
    MALE = "M"
    FEMALE = "F"
    OTHER = "O"


class Patient(BaseModel):
    """A patient receiving care in the MedAgents system."""
    
    patient_id: str = Field(description="Unique identifier for the patient")
    age_years: int = Field(ge=0, le=120, description="Age in years")
    sex: Sex
    date_of_birth: date | None = Field(default=None, description="Optional DOB")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    @field_validator("patient_id")
    @classmethod
    def validate_patient_id(cls, v: str) -> str:
        """Ensure the ID is not empty and starts with 'P-'."""
        if not v.strip():
            raise ValueError("patient_id cannot be empty")
        if not v.startswith("P-"):
            raise ValueError("patient_id must start with 'P-' (e.g., P-001)")
        return v
