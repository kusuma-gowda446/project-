"""Domain-specific type aliases for MedAgents.

These aliases make function signatures self-documenting.
A function that returns ``Odds`` tells the reader more than
one that returns ``float``.
"""

from typing import NewType

# An identifier (UUID string). Not validated here — validation lives in schemas/.
PatientId = NewType("PatientId", str)
LabId = NewType("LabId", str)
CaseId = NewType("CaseId", str)
EvidenceId = NewType("EvidenceId", str)

# Numeric domain types for the Bayesian engine.
# Keeping them distinct prevents accidental mixing at the type-checker level.
Probability = NewType("Probability", float)  # always in [0.0, 1.0]
Odds = NewType("Odds", float)                # always >= 0.0
LogOdds = NewType("LogOdds", float)          # can be negative
LikelihoodRatio = NewType("LikelihoodRatio", float)  # strictly > 0.0

# Clinical measurement types.
# These carry units, so naming them separately forces callers to be explicit.
PlateletCount = NewType("PlateletCount", float)  # cells/µL
Temperature = NewType("Temperature", float)      # Celsius


# --- Helper Functions for Bayesian Math ------------------------------------

def is_probability(value: float) -> bool:
    """Return True if value lies within the closed interval [0.0, 1.0]."""
    return 0.0 <= value <= 1.0


def odds_to_probability(odds: float) -> float:
    """Convert odds to probability using p = odds / (1 + odds)."""
    if odds < 0:
        raise ValueError(f"Odds cannot be negative, got {odds}")
    probability = odds / (1.0 + odds)
    if not is_probability(probability):
        raise ValueError(f"Probability {probability} outside [0,1] for odds {odds}")
    return probability


def probability_to_odds(probability: float) -> float:
    """Convert probability to odds using o = p / (1 - p)."""
    if not is_probability(probability):
        raise ValueError(f"Probability {probability} outside [0,1]")
    if probability in (0.0, 1.0):
        raise ValueError("Cannot convert probability 0 or 1 to finite odds")
    return probability / (1.0 - probability)
