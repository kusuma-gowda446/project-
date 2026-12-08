"""The Orchestrator: Coordinates the entire MedAgents workflow."""

from medagents.agents.proposer.proposer import CandidateProposer
from medagents.agents.advocate.devil_advocate import DevilAdvocate
from medagents.agents.judge.citation_auditor import CitationAuditor
from medagents.planning.test_recommender import ActivePlanner
from medagents.verifiers.verification_engine import VerificationEngine
from medagents.scoring.bayesian_scorer import BayesianScorer
from medagents.knowledge.disease_repository import DiseaseRepository


class Orchestrator:
    def __init__(self, knowledge_repo: DiseaseRepository):
        self.proposer = CandidateProposer()
        self.verifier = VerificationEngine()
        self.scorer = BayesianScorer()
        self.auditor = CitationAuditor()
        self.advocate = DevilAdvocate()
        self.planner = ActivePlanner()  # Agent 4
        self.repo = knowledge_repo

    def run_pipeline(self, symptoms: list[str], lab_findings: list[str]) -> dict:
        print("1. Proposer: Generating candidates...")
        candidates = self.proposer.propose(symptoms, lab_findings)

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

        print("3. Citation Auditor: Auditing guidelines...")
        audits = {}
        for disease in results.keys():
            audits[disease] = self.auditor.audit_claim(disease, symptoms)

        print("4. Devil's Advocate: Challenging the diagnosis...")
        challenges = self.advocate.challenge(symptoms, list(results.keys()))
        
        print("5. Active Planner: Recommending next steps...")
        # We pass the challenges from the Advocate directly into the Planner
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
