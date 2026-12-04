"""Unit tests for Module 1: Constants, Exceptions, and Types."""

import pytest
from medagents.core.constants import (
    ALLOWED_UNITS,
    LR_UNCONFIRMED,
    TrustTier,
    SCORING_BLOCKED_TIERS,
)
from medagents.core.exceptions import (
    MedAgentsError,
    TrustTierViolation,
)
from medagents.core.types import (
    is_probability,
    odds_to_probability,
    probability_to_odds,
)


def test_trust_tier_values() -> None:
    # Ensure all 6 tiers exist
    assert TrustTier.T1 == "T1"
    assert TrustTier.T6 == "T6"


def test_t6_is_blocked_from_scoring() -> None:
    # The roadmap rule: T6 cannot change the score
    assert TrustTier.T6 in SCORING_BLOCKED_TIERS
    assert TrustTier.T1 not in SCORING_BLOCKED_TIERS


def test_unconfirmed_lr_is_neutral() -> None:
    # The LR for T6 must always be 1.0
    assert LR_UNCONFIRMED == 1.0


def test_exception_hierarchy() -> None:
    # Ensure custom errors inherit from the base MedAgentsError
    assert issubclass(TrustTierViolation, MedAgentsError)


@pytest.mark.parametrize(
    "value, expected",
    [
        (0.0, True),
        (1.0, True),
        (0.5, True),
        (-0.0001, False),
        (1.0001, False),
        (float("nan"), False),
    ],
)
def test_is_probability(value: float, expected: bool) -> None:
    # Test the probability boundary checker
    assert is_probability(value) is expected


def test_bayesian_math_teaching_example() -> None:
    # Prior 20% * LR 2 = Posterior 33.33%
    prior_prob = 0.20
    prior_odds = probability_to_odds(prior_prob)
    assert abs(prior_odds - 0.25) < 1e-9

    posterior_odds = prior_odds * 2.0
    assert abs(posterior_odds - 0.5) < 1e-9

    posterior_prob = odds_to_probability(posterior_odds)
    assert abs(posterior_prob - 0.33333333) < 1e-7


def test_negative_odds_rejected() -> None:
    with pytest.raises(ValueError):
        odds_to_probability(-1.0)
