"""Laboratory data models for MedAgents.

Pydantic models are used to validate incoming laboratory data.
If the data does not match these types, Pydantic raises a
ValidationError before the data can enter the clinical pipeline.
"""

from datetime import datetime
from pydantic import BaseModel, Field, field_validator
from medagents.core.constants import TrustTier

class LabResult(BaseModel):
    """A single laboratory measurement."""
    
    lab_id: str
    patient_id: str
    test_name: str
    value: float = Field(gt=0, description="Must be a positive number")
    unit: str
    collected_at: datetime
    trust_tier: TrustTier

    @field_validator("unit")
    @classmethod
    def validate_unit(cls, v: str) -> str:
        """Ensure the unit is one we explicitly support."""
        allowed_units = {"cells/µL", "g/dL", "mg/L", "mmol/L", "IU/L"}
        if v not in allowed_units:
            raise ValueError(f"Unsupported unit '{v}'. Must be one of {allowed_units}")
        return v
