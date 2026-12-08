"""Rebuilds the current Case Graph from the event history."""

import networkx as nx
from medagents.graph.event_store import CaseEvent
from medagents.graph.nodes import NodeType
from medagents.graph.edges import EdgeType


class StateManager:
    """Converts a list of events into a live NetworkX graph."""

    def __init__(self):
        self.graph = nx.MultiDiGraph()

    def build_from_events(self, events: list[CaseEvent]) -> nx.MultiDiGraph:
        self.graph.clear()
        for event in events:
            self._apply_event(event)
        return self.graph

    def _apply_event(self, event: CaseEvent) -> None:
        if event.event_type == "PATIENT_ADDED":
            self.graph.add_node(
                event.payload["node_id"],
                node_type=NodeType.PATIENT.value,
                label="Patient",
                trust_tier=event.trust_tier.value,
            )
        elif event.event_type == "SYMPTOM_ADDED":
            symptom_id = event.payload["node_id"]
            self.graph.add_node(
                symptom_id,
                node_type=NodeType.SYMPTOM.value,
                label=event.payload["label"],
                trust_tier=event.trust_tier.value,
            )
            self.graph.add_edge(
                event.patient_id,
                symptom_id,
                edge_type=EdgeType.HAS_SYMPTOM.value,
                trust_tier=event.trust_tier.value,
            )
        elif event.event_type == "LAB_ADDED":
            lab_id = event.payload["node_id"]
            self.graph.add_node(
                lab_id,
                node_type=NodeType.LAB_RESULT.value,
                label=event.payload["label"],
                trust_tier=event.trust_tier.value,
            )
            self.graph.add_edge(
                event.patient_id,
                lab_id,
                edge_type=EdgeType.HAS_LAB.value,
                trust_tier=event.trust_tier.value,
            )
        elif event.event_type == "CANDIDATE_PROPOSED":
            disease_id = event.payload["node_id"]
            self.graph.add_node(
                disease_id,
                node_type=NodeType.DISEASE.value,
                label=event.payload["label"],
                trust_tier=event.trust_tier.value,
            )
            self.graph.add_edge(
                event.patient_id,
                disease_id,
                edge_type=EdgeType.SUSPECTED.value,
                trust_tier=event.trust_tier.value,
            )
    def get_symptoms_from_graph(self, patient_id: str) -> list[str]:
        """Extract all symptom labels connected to the patient."""
        symptoms = []
        if patient_id in self.graph:
            # Get all outgoing edges from the patient
            for _, target, data in self.graph.out_edges(patient_id, data=True):
                if data.get("edge_type") == "HAS_SYMPTOM":
                    # Get the label of the target node
                    label = self.graph.nodes[target].get("label", "")
                    if label:
                        symptoms.append(label.lower())
        return symptoms
