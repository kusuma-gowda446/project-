"""FastAPI Application for MedAgents."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from medagents.orchestration.orchestrator import Orchestrator
from medagents.knowledge.disease_repository import DiseaseRepository
from medagents.agents.advocate.devil_advocate import DevilAdvocate

app = FastAPI(title="MedAgents API", version="0.1.0")

# Allow the frontend to talk to the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the knowledge base once at startup
repo = DiseaseRepository.load_from_json('data/synthetic/knowledge_base/diseases.json')
orchestrator = Orchestrator(knowledge_repo=repo)
advocate = DevilAdvocate()

class ClinicalInput(BaseModel):
    symptoms: list[str]
    lab_findings: list[str]

class ClinicalResponse(BaseModel):
    candidates: dict
    audits: dict
    challenges: list[str]
    recommendations: list[dict]  # <-- Add this line

@app.post("/api/analyze", response_model=ClinicalResponse)
async def analyze_case(data: ClinicalInput):
    """Run the full MedAgents pipeline."""
    
    # 1. Proposer & Math Pipeline
    results = orchestrator.run_pipeline(data.symptoms, data.lab_findings)
    
    # 2. Devil's Advocate
    candidate_names = list(results.keys())
    challenges = advocate.challenge(data.symptoms, candidate_names)
    
    return ClinicalResponse(
        candidates=results,
        challenges=challenges
    )

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "service": "MedAgents"}
