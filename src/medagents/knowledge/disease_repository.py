"""Loads and queries the disease knowledge base."""

import json
from medagents.schemas.disease import DiseaseRecord, KnowledgeBase


class DiseaseRepository:
    """Holds all diseases and allows querying by symptom."""

    def __init__(self, diseases: list[DiseaseRecord]):
        self.diseases = diseases

    @classmethod
    def load_from_json(cls, filepath: str) -> "DiseaseRepository":
        """Load the knowledge base from a JSON file."""
        with open(filepath, "r", encoding="utf-8") as f:
            raw_data = json.load(f)

        # Validate with Pydantic
        validated_data = KnowledgeBase(**raw_data)
        return cls(validated_data.diseases)

    def get_diseases_by_symptom(self, symptom: str) -> list[DiseaseRecord]:
        """Return all diseases that list the given symptom."""
        symptom_lower = symptom.lower()
        return [
            d for d in self.diseases
            if any(s.lower() == symptom_lower for s in d.symptoms)
        ]

    def get_all_diseases(self) -> list[DiseaseRecord]:
        return self.diseases
