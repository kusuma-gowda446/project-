"""Immutable event store for the Case Graph."""

from dataclasses import dataclass
from datetime import datetime
from medagents.core.constants import TrustTier


@dataclass(frozen=True)
class CaseEvent:
    """A single, unchangeable action in a patient's case history."""
    event_id: str
    patient_id: str
    event_type: str
    payload: dict
    trust_tier: TrustTier
    timestamp: datetime


class EventStore:
    """Holds the full history of events for all patients."""

    def __init__(self):
        self._events: list[CaseEvent] = []

    def append(self, event: CaseEvent) -> None:
        self._events.append(event)

    def get_events_for_patient(self, patient_id: str) -> list[CaseEvent]:
        return [e for e in self._events if e.patient_id == patient_id]
