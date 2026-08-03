"""
Patch.ai — Incident Neural Retrieval Engine
"""

from __future__ import annotations

from typing import List, Tuple
import numpy as np


class IncidentRetrievalEngine:
    """Nearest neighbor search over incident code vectors using cosine similarity."""

    def __init__(self):
        self.file_paths: List[str] = []
        self.embeddings: np.ndarray | None = None

    def index(self, file_paths: List[str], embeddings: np.ndarray):
        self.file_paths = file_paths
        self.embeddings = embeddings

    def search(self, query_vec: np.ndarray, top_k: int = 5) -> List[Tuple[str, float]]:
        if self.embeddings is None or len(self.file_paths) == 0:
            return []

        # Cosine similarity
        norm_q = query_vec / (np.linalg.norm(query_vec) + 1e-8)
        norms_emb = np.linalg.norm(self.embeddings, axis=1, keepdims=True) + 1e-8
        norm_embs = self.embeddings / norms_emb

        sims = np.dot(norm_embs, norm_q)
        top_indices = np.argsort(sims)[::-1][:top_k]

        return [(self.file_paths[idx], float(sims[idx])) for idx in top_indices]
