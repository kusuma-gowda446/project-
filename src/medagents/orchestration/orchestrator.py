"""The Orchestrator: Coordinates the entire MedAgents workflow using the Case Graph."""

from medagents.agents.proposer.proposer import CandidateProposer
from medagents.agents.advocate.devil_advocate import DevilAdvocate
from medagents.agents.judge.citation_auditor import CitationAuditor
from medagents.planning.test_recommender import ActivePlanner
from medagents.verifiers.verification_engine import VerificationEngine
from medagents.scoring.bayesian_scorer import BayesianScorer
from medagents.knowledge.disease_repository import DiseaseRepository
from medagents.graph.state_manager import StateManager
from medagents.graph.event_store import CaseEvent
from medagents.database.pipeline_saver import save_pipeline_result
from medagents.core.constants import TrustTier
from datetime import datetime
import uuid


class Orchestrator:
    def __init__(self, knowledge_repo: DiseaseRepository):
        self.proposer = CandidateProposer()
        self.verifier = VerificationEngine()
        self.scorer = BayesianScorer()
        self.auditor = CitationAuditor()
        self.advocate = DevilAdvocate()
        self.planner = ActivePlanner()
        self.repo = knowledge_repo
        self.state_manager = StateManager()

    def run_pipeline(self, patient_id: str, events: list[CaseEvent]) -> dict:
        """Execute the full pipeline using the Case Graph."""
        
        # 1. Build the current graph from the event history
        print("0. StateManager: Building Case Graph from events...")
        graph = self.state_manager.build_from_events(events)
        
        # 2. Extract symptoms from the graph
        symptoms = self.state_manager.get_symptoms_from_graph(patient_id)
        print(f"   Symptoms found in graph: {symptoms}")
        
        if not symptoms:
            return {"error": "No symptoms found in the Case Graph."}

        # 3. Proposer generates candidates
        print("1. Proposer: Generating candidates...")
        candidates = self.proposer.propose(symptoms, [])
        
        # 4. Bayesian Scorer (simulated LRs for now)
        print("2. Bayesian Scorer: Calculating probabilities...")
        results = {}
        evidence_lrs = [2.0] 
        
        for disease_name in candidates:
            disease_record = next(
                (d for d in self.repo.get_all_diseases() if d.name.lower() == disease_name.lower()), None
            )
            if disease_record:
                posterior = self.scorer.calculate_posterior(disease_record.prior_probability, evidence_lrs)
                results[disease_name] = {
                    "prior": disease_record.prior_probability,
                    "posterior": posterior
                }

        # 5. Citation Auditor
        print("3. Citation Auditor: Auditing guidelines...")
        audits = {}
        for disease in results.keys():
            audits[disease] = self.auditor.audit_claim(disease, symptoms)

        # 6. Devil's Advocate
        print("4. Devil's Advocate: Challenging the diagnosis...")
        challenges = self.advocate.challenge(symptoms, list(results.keys()))
        
        # 7. Active Planner
        print("5. Active Planner: Recommending next steps...")
        recommendations = self.planner.recommend_next_steps(
            disease="Top Candidate", 
            missing_symptoms=challenges
        )
                
        return {
            "candidates": results,
            "audits": audits,
            "challenges": challenges,
            "recommendations": recommendations
        }
