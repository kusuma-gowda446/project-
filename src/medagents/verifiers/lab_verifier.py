"""Lab Verifier: checks laboratory values against allowed units and timeframes."""

from datetime import datetime, timedelta
from medagents.schemas.laboratory import LabResult


class LabVerifier:
    """Verifies that lab results are valid and recent."""

    def __init__(self, validity_window_hours: int = 24):
        self.validity_window_hours = validity_window_hours

    def verify(self, lab: LabResult) -> tuple[bool, str]:
        """Returns (is_valid, reason)."""
        
        # 1. Check unit (Pydantic already does this, but Verifiers double-check)
        allowed_units = {"cells/µL", "g/dL", "mg/L", "mmol/L", "IU/L"}
        if lab.unit not in allowed_units:
            return False, f"Invalid unit: {lab.unit}"

        # 2. Check if the lab is expired (older than 24 hours)
        now = datetime.now(lab.collected_at.tzinfo)
        age = now - lab.collected_at
        
        if age > timedelta(hours=self.validity_window_hours):
            return False, f"Lab expired (collected {age} ago)"

        # 3. All checks passed
        return True, "Valid"
