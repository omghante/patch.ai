"""
Patch.ai — PyTorch Incident Dataset Wrapper
"""

from __future__ import annotations

from typing import List, Dict, Any
import torch
from torch.utils.data import Dataset


class IncidentDataset(Dataset):
    """PyTorch Dataset yielding (stack_trace_query, root_cause_label) pairs."""

    def __init__(self, samples: List[Dict[str, Any]]):
        self.samples = samples

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, idx: int) -> Dict[str, Any]:
        return self.samples[idx]
