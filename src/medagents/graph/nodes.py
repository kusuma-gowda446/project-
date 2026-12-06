"""Node definitions for the Case Graph."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class NodeType(str, Enum):
    PATIENT = "PATIENT"
    SYMPTOM = "SYMPTOM"
    LAB_RESULT = "LAB_RESULT"
    DISEASE = "DISEASE"
    EVIDENCE = "EVIDENCE"
    RISK_FACTOR = "RISK_FACTOR"


@dataclass
class GraphNode:
    node_id: str
    node_type: NodeType
    label: str
    trust_tier: str
    properties: dict[str, Any] = field(default_factory=dict)
