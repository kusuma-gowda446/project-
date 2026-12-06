"""A deterministic mock model for testing the pipeline."""

class MockModel:
    """Simulates an LLM response without calling an actual API."""
    
    def generate(self, prompt: str) -> str:
        """Return a hardcoded JSON response based on the prompt."""
        # If the prompt contains fever, suggest these diseases
        if "fever" in prompt.lower():
            return '{"candidates": ["Dengue", "Malaria", "Scrub Typhus"]}'
        return '{"candidates": []}'
