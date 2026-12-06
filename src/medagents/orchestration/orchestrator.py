"""The Orchestrator: Coordinates the entire MedAgents workflow.

It wires together the Proposer, Verifiers, and Bayesian Scorer.
"""

from medagents.agents.proposer.proposer import CandidateProposer
from medagents.verifiers.verification_engine import VerificationEngine
from medagents.scoring.bayesian_scorer import BayesianScorer
from medagents.knowledge.disease_repository import DiseaseRepository


class Orchestrator:
    """The pipeline manager."""

    def __init__(self, knowledge_repo: DiseaseRepository):
        self.proposer = CandidateProposer()
        self.verifier = VerificationEngine()
        self.scorer = BayesianScorer()
        self.repo = knowledge_repo

    def run_pipeline(self, symptoms: list[str], lab_findings: list[str]) -> dict:
        """Execute the full reasoning pipeline for a patient case."""
        
        # Step 1: Proposer generates candidates
        print("1. Proposer: Generating candidates...")
        candidates = self.proposer.propose(symptoms, lab_findings)
        print(f"   Candidates: {candidates}")

        # Step 2: Mock Verification (In the real system, this pulls from the Case Graph)
        # We assume the lab is a T2 verified lab
        print("2. Verifiers: Checking evidence...")
        evidence_lrs = [2.0]  # Simulating one verified evidence with LR 2.0

        # Step 3: Bayesian Scoring for each candidate
        print("3. Bayesian Scorer: Calculating probabilities...")
        results = {}
        
        for disease_name in candidates:
            # Find the prior probability in the knowledge base
            disease_record = next(
                (d for d in self.repo.get_all_diseases() if d.name.lower() == disease_name.lower()),
                None
            )
            
            if disease_record:
                prior = disease_record.prior_probability
                posterior = self.scorer.calculate_posterior(prior, evidence_lrs)
                results[disease_name] = {
                    "prior": prior,
                    "posterior": posterior
                }
            else:
                results[disease_name] = "Unknown disease (not in knowledge base)"
                
        return results
