"""The Citation Auditor Agent.

Its job is to check if a proposed disease or clinical claim is
actually supported by a verified guideline or medical evidence.
"""

import json
from medagents.models.openai_client import GroqClient
from medagents.core.exceptions import ProposerError

class CitationAuditor:
    def __init__(self, model=None):
        self.model = model if model else GroqClient()

    def audit_claim(self, disease: str, symptoms: list[str]) -> str:
        """Ask the LLM to verify if the symptoms actually match the disease."""
        prompt = f"""You are a Clinical Citation Auditor.
A system proposed the disease: {disease}
Based on these symptoms: {', '.join(symptoms)}

Does standard medical literature strongly support this connection?
Return ONLY a JSON object with a single key 'audit_result' containing either 'SUPPORTED' or 'WEAK_EVIDENCE'.
Example: {{"audit_result": "SUPPORTED"}}
"""
        try:
            raw_response = self.model.generate(prompt)
            data = json.loads(raw_response)
            return data.get("audit_result", "WEAK_EVIDENCE")
        except Exception as e:
            raise ProposerError(f"Citation Auditor failed: {e}")
