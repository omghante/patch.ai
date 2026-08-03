"""
Patch.ai — Candidate Ranker
"""

from __future__ import annotations

from typing import List, Tuple
from memory.relevance import RelevanceScorer


class Ranker:
    """Reranks candidate root-cause files using graph topology and stack depth heuristics."""

    def __init__(self, relevance_scorer: RelevanceScorer):
        self.scorer = relevance_scorer

    def rank(self, candidates: List[Tuple[str, float]], top_k: int = 5) -> List[Tuple[str, float]]:
        ranked: List[Tuple[str, float]] = []

        for path, base_score in candidates:
            rel_score = self.scorer.score_relevance(path)
            final_score = 0.5 * base_score + 0.5 * rel_score
            ranked.append((path, final_score))

        ranked.sort(key=lambda x: x[1], reverse=True)
        return ranked[:top_k]
