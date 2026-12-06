"""Verification Engine: The central hub for all deterministic checks."""

from medagents.schemas.laboratory import LabResult
from medagents.verifiers.lab_verifier import LabVerifier
from medagents.core.constants import TrustTier


class VerificationEngine:
    """Runs all verifiers on a piece of evidence."""
    
    def __init__(self):
        self.lab_verifier = LabVerifier(validity_window_hours=24)

    def verify_lab(self, lab: LabResult) -> tuple[bool, str]:
        """Verify a lab result through all applicable checks."""
        
        # 1. Check Trust Tier (T6 cannot be used for scoring)
        if lab.trust_tier == TrustTier.T6:
            return False, "Blocked: Unconfirmed machine extraction (T6) cannot be scored."
            
        # 2. Check the lab validity (unit, time window)
        is_valid, reason = self.lab_verifier.verify(lab)
        if not is_valid:
            return False, reason
            
        # 3. All checks passed
        return True, "Verified and safe for scoring"
