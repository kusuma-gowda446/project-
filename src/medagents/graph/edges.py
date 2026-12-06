"""Edge definitions for the Case Graph."""

from dataclasses import dataclass
from enum import Enum


class EdgeType(str, Enum):
    HAS_SYMPTOM = "HAS_SYMPTOM"
    HAS_LAB = "HAS_LAB"
    HAS_RISK_FACTOR = "HAS_RISK_FACTOR"
    SUPPORTS = "SUPPORTS"
    REFUTES = "REFUTES"
    SUSPECTED = "SUSPECTED"
    CONFIRMED_BY = "CONFIRMED_BY"


@dataclass
class GraphEdge:
    source_id: str
    target_id: str
    edge_type: EdgeType
    trust_tier: str
    weight: float = 1.0
