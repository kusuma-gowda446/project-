"""Connects the Orchestrator to the PostgreSQL database."""

from medagents.database.repositories import EventRepository
from medagents.graph.event_store import CaseEvent
from medagents.core.constants import TrustTier
from datetime import datetime
import uuid


def save_pipeline_result(patient_id: str, result: dict) -> None:
    """Save the results of a pipeline run to the database as events."""
    repo = EventRepository()

    # Save the candidates and their scores
    for disease, scores in result["candidates"].items():
        event = CaseEvent(
            event_id=str(uuid.uuid4()),
            patient_id=patient_id,
            event_type="BAYESIAN_SCORE_CALCULATED",
            payload={
                "disease": disease,
                "prior": scores["prior"],
                "posterior": scores["posterior"]
            },
            trust_tier=TrustTier.T2, # Verified math
            timestamp=datetime.now()
        )
        repo.save_event(event)

    # Save the Active Planner recommendations
    if "recommendations" in result:
        event = CaseEvent(
            event_id=str(uuid.uuid4()),
            patient_id=patient_id,
            event_type="PLANNER_RECOMMENDATIONS_GENERATED",
            payload={"recommendations": result["recommendations"]},
            trust_tier=TrustTier.T6, # AI suggestions are T6 until a doctor acts
            timestamp=datetime.now()
        )
        repo.save_event(event)

    print(f"✅ Pipeline results for patient {patient_id} saved to PostgreSQL.")
