"""
Patch.ai — Inference Retriever
"""

from __future__ import annotations

from typing import List, Tuple
import numpy as np
from model.query_encoder import QueryEncoder, QueryVocabulary
from model.retrieval import IncidentRetrievalEngine
import torch


class InferenceRetriever:
    """Combines QueryEncoder and RetrievalEngine to fetch candidate files for a query string."""

    def __init__(
        self,
        query_encoder: QueryEncoder,
        vocab: QueryVocabulary,
        retrieval_engine: IncidentRetrievalEngine,
    ):
        self.encoder = query_encoder
        self.vocab = vocab
        self.engine = retrieval_engine

    def retrieve(self, query: str, top_k: int = 10) -> List[Tuple[str, float]]:
        token_ids = torch.tensor([self.vocab.encode(query)], dtype=torch.long)
        self.encoder.eval()
        with torch.no_grad():
            vec = self.encoder(token_ids).squeeze(0).numpy()

        return self.engine.search(vec, top_k=top_k)
