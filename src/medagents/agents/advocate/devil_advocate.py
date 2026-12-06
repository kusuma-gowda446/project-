"""The Devil's Advocate Agent: Challenges the Proposer's reasoning."""

import json
from medagents.models.openai_client import GroqClient
from medagents.agents.advocate.prompts import build_advocate_prompt
from medagents.core.exceptions import ProposerError


class DevilAdvocate:
    def __init__(self, model=None):
        self.model = model if model else GroqClient()

    def challenge(self, symptoms: list[str], candidates: list[str]) -> list[str]:
        """Ask the LLM to find missing evidence or alternative diagnoses."""
        prompt = build_advocate_prompt(symptoms, candidates)
        
        try:
            raw_response = self.model.generate(prompt)
            data = json.loads(raw_response)
            missing_evidence = data.get("missing_evidence", [])
            
            if not isinstance(missing_evidence, list):
                raise ProposerError("LLM did not return a list of missing evidence.")
                
            return missing_evidence
            
        except json.JSONDecodeError:
            raise ProposerError("LLM did not return valid JSON.")
        except Exception as e:
            raise ProposerError(f"Advocate failed: {e}")
