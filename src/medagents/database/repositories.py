"""Repository to save and load CaseEvents from PostgreSQL."""

from medagents.database.connection import SessionLocal
from medagents.database.models import CaseEventDB
from medagents.graph.event_store import CaseEvent
from medagents.core.constants import TrustTier
from datetime import datetime


class EventRepository:
    """Handles saving events to the database and loading them back."""

    def save_event(self, event: CaseEvent) -> None:
        """Save a single CaseEvent to PostgreSQL."""
        with SessionLocal() as session:
            db_event = CaseEventDB(
                event_id=event.event_id,
                patient_id=event.patient_id,
                event_type=event.event_type,
                payload=event.payload,
                trust_tier=event.trust_tier.value,
                timestamp=event.timestamp
            )
            session.add(db_event)
            session.commit()

    def load_events_for_patient(self, patient_id: str) -> list[CaseEvent]:
        """Load all events for a patient from PostgreSQL."""
        with SessionLocal() as session:
            db_events = session.query(CaseEventDB).filter(
                CaseEventDB.patient_id == patient_id
            ).order_by(CaseEventDB.timestamp).all()

            # Convert database rows back into Pydantic/Python objects
            return [
                CaseEvent(
                    event_id=db_event.event_id,
                    patient_id=db_event.patient_id,
                    event_type=db_event.event_type,
                    payload=db_event.payload,
                    trust_tier=TrustTier(db_event.trust_tier),
                    timestamp=db_event.timestamp
                )
                for db_event in db_events
            ]
