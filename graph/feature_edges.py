"""
Patch.ai — Feature Edge Weight Calculator
"""

from __future__ import annotations

from typing import List, Dict
from graph.graph_builder import IncidentGraph


class FeatureEdgeWeightCalculator:
    """Calculates weighted edge relevance based on stack depth and call frequencies."""

    @staticmethod
    def calculate_weights(graph: IncidentGraph, modified_files: List[str] | None = None) -> IncidentGraph:
        modified_set = set(modified_files or [])
        for u, v, data in graph.graph.edges(data=True):
            edge_type = data.get("type", "")
            w = 1.0
            if edge_type == "TRIGGERED_BY":
                w = 2.5
            elif edge_type == "DEFINED_IN":
                w = 1.8
            elif edge_type == "DEPENDS_ON":
                w = 1.0

            if v in modified_set or u in modified_set:
                w *= 1.5

            graph.graph[u][v]["weight"] = float(w)

        return graph
