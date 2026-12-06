"""The Candidate Proposer Agent.

Reads the Case Graph, extracts symptoms, and asks the LLM
to propose candidate diseases.
"""

import json
from medagents.models.mock_model import MockModel
from medagents.agents.proposer.prompts import build_proposer_prompt
from medagents.core.exceptions import ProposerError


class CandidateProposer:
    def __init__(self, model=None):
        # If no model is provided, use the mock model for testing
        self.model = model if model else MockModel()

    def propose(self, symptoms: list[str], lab_findings: list[str]) -> list[str]:
        """Generate candidate diseases based on clinical findings."""
        prompt = build_proposer_prompt(symptoms, lab_findings)
        
        try:
            raw_response = self.model.generate(prompt)
            data = json.loads(raw_response)
            candidates = data.get("candidates", [])
            
            # Ensure it's a list of strings
            if not isinstance(candidates, list):
                raise ProposerError("LLM did not return a list of candidates.")
                
            return candidates
            
        except json.JSONDecodeError:
            raise ProposerError("LLM did not return valid JSON.")
        except Exception as e:
            raise ProposerError(f"Proposer failed: {e}")
