"""FastAPI Application for MedAgents."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import uuid

from medagents.orchestration.orchestrator import Orchestrator
from medagents.knowledge.disease_repository import DiseaseRepository
from medagents.graph.event_store import CaseEvent
from medagents.core.constants import TrustTier
from medagents.database.pipeline_saver import save_pipeline_result

app = FastAPI(title="MedAgents API", version="0.1.0")

# Allow the frontend to talk to the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Changed to allow everything
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the knowledge base once at startup
repo = DiseaseRepository.load_from_json('data/synthetic/knowledge_base/diseases.json')
orchestrator = Orchestrator(knowledge_repo=repo)

class ClinicalInput(BaseModel):
    symptoms: list[str]
    lab_findings: list[str]

class ClinicalResponse(BaseModel):
    candidates: dict
    audits: dict
    challenges: list[str]
    recommendations: list[dict]

@app.post("/api/analyze", response_model=ClinicalResponse)
async def analyze_case(data: ClinicalInput):
    """Run the full MedAgents pipeline using the Case Graph."""
    
    patient_id = "P-API-001"
    events = [
        CaseEvent(
            event_id=str(uuid.uuid4()), 
            patient_id=patient_id, 
            event_type="PATIENT_ADDED", 
            payload={"node_id": patient_id}, 
            trust_tier=TrustTier.T1, 
            timestamp=datetime.now()
        )
    ]
    
    for i, symptom in enumerate(data.symptoms):
        events.append(
            CaseEvent(
                event_id=str(uuid.uuid4()), 
                patient_id=patient_id, 
                event_type="SYMPTOM_ADDED", 
                payload={"node_id": f"SYM-{i}", "label": symptom}, 
                trust_tier=TrustTier.T1, 
                timestamp=datetime.now()
            )
        )

    results = orchestrator.run_pipeline(patient_id=patient_id, events=events)
    save_pipeline_result(patient_id, results)
    
    return ClinicalResponse(
        candidates=results["candidates"],
        audits=results["audits"],
        challenges=results["challenges"],
        recommendations=results["recommendations"]
    )

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "service": "MedAgents"}
