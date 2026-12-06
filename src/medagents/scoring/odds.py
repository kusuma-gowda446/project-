"""Mathematical helpers for converting between probability and odds."""

import math
from medagents.core.types import Probability, Odds, LogOdds


def probability_to_odds(p: float) -> float:
    """Convert probability (0 to 1) to odds."""
    if not (0.0 < p < 1.0):
        raise ValueError("Probability must be strictly between 0 and 1")
    return p / (1.0 - p)


def odds_to_probability(o: float) -> float:
    """Convert odds back to probability."""
    if o < 0:
        raise ValueError("Odds cannot be negative")
    return o / (1.0 + o)


def odds_to_log_odds(o: float) -> float:
    """Convert odds to log-odds (natural log)."""
    if o <= 0:
        raise ValueError("Odds must be strictly greater than 0")
    return math.log(o)


def log_odds_to_odds(lo: float) -> float:
    """Convert log-odds back to odds."""
    return math.exp(lo)
