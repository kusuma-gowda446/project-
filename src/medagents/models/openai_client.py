
"""Connects to a hosted LLM API (Groq via OpenAI-compatible endpoint)."""

import os
from dotenv import load_dotenv
from openai import OpenAI
from medagents.core.exceptions import ProposerError

# Load environment variables from .env file
load_dotenv(override=True)


class GroqClient:
    """A wrapper for Groq using the OpenAI SDK."""

    def __init__(self):
        # Look for the Groq key specifically
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ProposerError("GROQ_API_KEY environment variable is not set.")

        # Point the OpenAI client to Groq's endpoint
        self.client = OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=api_key,
        )
        # Use a capable Groq model. 'llama-3.1-8b-instant' is fast and free.
        self.model_name = os.getenv("LLM_MODEL", "openai/gpt-oss-20b")

    def generate(self, prompt: str) -> str:
        """Send a prompt to Groq and return the raw response string."""
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful clinical assistant. Output ONLY valid JSON."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,  # Deterministic as possible
                response_format={"type": "json_object"}  # Force JSON output
            )
            return response.choices[0].message.content
        except Exception as e:
            raise ProposerError(f"Groq API failed: {e}")
