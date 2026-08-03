"""
Patch.ai — Root Cause Search Engine
"""

from __future__ import annotations

from typing import List, Tuple
from model.retrieval import IncidentRetrievalEngine


class RootCauseSearchEngine:
    """Executes vector similarity search to find potential root-cause code files."""

    def __init__(self, retrieval_engine: IncidentRetrievalEngine):
        self.retrieval_engine = retrieval_engine

    def search_candidates(self, query_vec, top_k: int = 5) -> List[Tuple[str, float]]:
        return self.retrieval_engine.search(query_vec, top_k=top_k)
