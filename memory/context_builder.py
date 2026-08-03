"""
Patch.ai — Patch Context Builder
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict, Tuple
from graph.graph_builder import IncidentGraph


@dataclass
class IncidentContext:
    query: str
    feature: str
    files: List[str]
    scores: Dict[str, float] = field(default_factory=dict)
    dependencies: List[str] = field(default_factory=list)
    related_features: List[str] = field(default_factory=list)


class ContextBuilder:
    """Assembles comprehensive context for root cause explanation and patch proposal."""

    def __init__(self, graph: IncidentGraph, labels: Dict[str, str]):
        self.graph = graph
        self.labels = labels

    def build(self, query: str, ranked_candidates: List[Tuple[str, float]], max_files: int = 5) -> IncidentContext:
        files = [p for p, s in ranked_candidates[:max_files]]
        scores = {p: float(s) for p, s in ranked_candidates[:max_files]}

        deps: List[str] = []
        for f in files:
            if self.graph.graph.has_node(f):
                for _, target, data in self.graph.graph.out_edges(f, data=True):
                    if data.get("type") == "DEPENDS_ON":
                        deps.append(target)

        feature_cat = self.labels.get(files[0], "core") if files else "core"

        return IncidentContext(
            query=query,
            feature=feature_cat,
            files=files,
            scores=scores,
            dependencies=list(set(deps))[:5],
            related_features=[feature_cat]
        )
