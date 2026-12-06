"""Prompt templates for the Candidate Proposer."""

def build_proposer_prompt(symptoms: list[str], lab_findings: list[str]) -> str:
    """Construct the prompt for the LLM."""
    symptom_str = ", ".join(symptoms)
    lab_str = ", ".join(lab_findings)
    
    return f"""You are a clinical decision-support AI.
A patient presents with the following:
Symptoms: {symptom_str}
Lab Findings: {lab_str}

Your task is to propose possible diseases to consider.
DO NOT calculate probabilities. DO NOT assign likelihoods.
Return ONLY a JSON object with a single key 'candidates' containing a list of disease names.

Example format:
{{"candidates": ["Dengue", "Malaria"]}}
"""
