"""
Patch.ai — Relevance & Risk Scorer
"""

from __future__ import annotations

from typing import Dict
from graph.graph_builder import IncidentGraph


class RelevanceScorer:
    """Calculates connectivity-based relevance score for candidate root-cause files."""

    def __init__(self, graph: IncidentGraph, labels: Dict[str, str]):
        self.graph = graph
        self.labels = labels

    def score_relevance(self, file_path: str) -> float:
        if not self.graph.graph.has_node(file_path):
            return 0.1

        degree = self.graph.graph.degree(file_path)
        # Normalized degree score
        return min(1.0, 0.2 + 0.1 * degree)
