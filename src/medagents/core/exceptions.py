"""Custom exception hierarchy for MedAgents.

All project exceptions inherit from MedAgentsError so callers can
catch the whole family with one except clause if needed.
"""


class MedAgentsError(Exception):
    """Base class for all MedAgents exceptions."""


# --- Ingestion errors --------------------------------------------------------

class IngestionError(MedAgentsError):
    """Raised when patient data cannot be parsed or validated."""

class InvalidValueError(IngestionError):
    """Raised when a numeric value is clinically impossible (e.g., negative platelets)."""

class PIILeakError(IngestionError):
    """Raised when de-identification fails and PII remains in output.

    This is a hard failure. The pipeline must stop immediately.
    """


# --- Graph errors ------------------------------------------------------------

class GraphError(MedAgentsError):
    """Raised for case graph construction or validation failures."""


class TrustTierViolation(GraphError):
    """Raised when evidence attempts to bypass its trust tier rules.

    Example: T6 evidence trying to influence the Bayesian score.
    """


# --- Verification errors -----------------------------------------------------

class VerificationError(MedAgentsError):
    """Raised when a verifier cannot reach a pass/fail decision."""


# --- Scoring errors ----------------------------------------------------------

class ScoringError(MedAgentsError):
    """Raised for invalid Bayesian score inputs (e.g., negative LR)."""


# --- Orchestration errors ----------------------------------------------------

class WorkflowError(MedAgentsError):
    """Raised when the orchestration pipeline cannot complete."""


class CheckpointNotPassed(WorkflowError):
    """Raised when the pipeline tries to advance without a human checkpoint."""
# --- Agent / LLM errors ------------------------------------------------------

class ProposerError(MedAgentsError):
    """Raised when the Candidate Proposer fails (bad JSON, API error, etc.)."""


class MockFallbackError(ProposerError):
    """Raised when the mock model is used where a real LLM is required."""
