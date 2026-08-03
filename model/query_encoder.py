"""
Patch.ai — Query Encoder & Vocabulary
"""

from __future__ import annotations

from typing import List, Dict
import torch
import torch.nn as nn


class QueryVocabulary:
    def __init__(self):
        self.word2idx: Dict[str, int] = {"<PAD>": 0, "<UNK>": 1}
        self.idx2word: Dict[int, str] = {0: "<PAD>", 1: "<UNK>"}

    def build_from_paths(self, file_paths: List[str]):
        for fp in file_paths:
            tokens = fp.replace("/", " ").replace(".", " ").replace("_", " ").split()
            for t in tokens:
                t_lower = t.lower()
                if t_lower not in self.word2idx:
                    idx = len(self.word2idx)
                    self.word2idx[t_lower] = idx
                    self.idx2word[idx] = t_lower

    @property
    def size(self) -> int:
        return len(self.word2idx)

    def encode(self, query: str, max_len: int = 16) -> List[int]:
        tokens = query.replace("/", " ").replace(".", " ").replace("_", " ").split()
        indices = [self.word2idx.get(t.lower(), 1) for t in tokens[:max_len]]
        while len(indices) < max_len:
            indices.append(0)
        return indices


class QueryEncoder(nn.Module):
    def __init__(self, vocab_size: int, embed_dim: int = 32):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=0)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        embedded = self.embedding(token_ids)
        return embedded.mean(dim=1)
