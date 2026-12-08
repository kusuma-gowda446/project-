"""FastAPI Application for MedAgents."""
from medagents.database.pipeline_saver import save_pipeline_result
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from medagents.database.pipeline_saver import save_pipeline_result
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
    """Run the full MedAgents pipeline and save to database."""
    
    # 1. Run the full pipeline (Proposer -> Math -> Auditor -> Advocate -> Planner)
    results = orchestrator.run_pipeline(data.symptoms, data.lab_findings)
    
    # 2. Save the results to PostgreSQL
    save_pipeline_result("P-1001", results)
    
    # 3. Return the formatted response
    return ClinicalResponse(
        candidates=results["candidates"],
        audits=results["audits"],
        challenges=results["challenges"],
        recommendations=results["recommendations"]
    )
