"""Project-wide constants for MedAgents.

This module contains values that are used across many modules.
Keeping them in one place prevents magic numbers and magic strings
scattered through the codebase.
"""

from enum import Enum


class TrustTier(str, Enum):
    """Six trust tiers for evidence in the case graph.

    T1 is clinician-confirmed (highest trust).
    T6 is unconfirmed machine extraction (lowest trust, cannot change score).
    """

    T1 = "T1"  # Clinician-confirmed history and examination
    T2 = "T2"  # Electronic laboratory system feed
    T3 = "T3"  # Verified radiologist report
    T4 = "T4"  # OCR result validated at Checkpoint 1
    T5 = "T5"  # Validated deep-learning image finding
    T6 = "T6"  # Unconfirmed machine extraction


# Trust tiers that are eligible to influence mathematical scoring.
SCORING_ELIGIBLE_TIERS: frozenset[TrustTier] = frozenset({
    TrustTier.T1,
    TrustTier.T2,
    TrustTier.T3,
    TrustTier.T4,
    TrustTier.T5,
})


# Trust tiers that cannot change the score.
# The roadmap rule states: LR_T6 = 1.0
SCORING_BLOCKED_TIERS: frozenset[TrustTier] = frozenset({TrustTier.T6})


class HumanCheckpoint(str, Enum):
    """The two human checkpoints in the workflow."""

    CP1 = "CP1"  # Clinician validates patient information
    CP2 = "CP2"  # Clinician reviews decision-support output


class LogLevel(str, Enum):
    """Allowed log levels (mirrors Python's logging module)."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"
# The exact Likelihood Ratio value for unconfirmed data (T6).
# The roadmap rule states: LR_T6 = 1.0
LR_UNCONFIRMED: float = 1.0
