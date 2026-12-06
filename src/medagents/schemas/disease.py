"""Pydantic schema for the Medical Knowledge Base."""

from pydantic import BaseModel, Field


class DiseaseRecord(BaseModel):
    id: str
    name: str
    description: str
    symptoms: list[str]
    region: str
    prior_probability: float = Field(ge=0.0, le=1.0, description="Must be between 0 and 1")


class KnowledgeBase(BaseModel):
    diseases: list[DiseaseRecord]
