"""
Patch.ai — PatchGNN Neural Network Architecture

Graph Convolutional Network (GCN) that propagates exception signals across Incident-Code Graphs to predict root cause files/symbols.
"""

from __future__ import annotations

from typing import List, Dict
import torch
import torch.nn as nn
import torch.nn.functional as F
from graph.graph_builder import IncidentGraph


class GCNLayer(nn.Module):
    """Simple 2-hop Graph Convolutional Layer."""

    def __init__(self, in_features: int, out_features: int):
        super().__init__()
        self.linear = nn.Linear(in_features, out_features)

    def forward(self, x: torch.Tensor, neighbor_indices: torch.Tensor) -> torch.Tensor:
        # Aggregation from neighbors
        num_nodes = x.size(0)
        aggregated = torch.zeros_like(x)
        for i in range(num_nodes):
            neighbors = neighbor_indices[i]
            valid_n = neighbors[neighbors >= 0]
            if len(valid_n) > 0:
                aggregated[i] = x[valid_n].mean(dim=0)
            else:
                aggregated[i] = x[i]

        out = self.linear(x + aggregated)
        return F.relu(out)


class PatchGNN(nn.Module):
    """Root-Cause Analysis Graph Neural Network for Patch.ai."""

    def __init__(self, input_dim: int = 128, hidden_dim: int = 64, embed_dim: int = 32):
        super().__init__()
        self.gcn1 = GCNLayer(input_dim, hidden_dim)
        self.gcn2 = GCNLayer(hidden_dim, embed_dim)
        self.rca_head = nn.Linear(embed_dim, 1)

    def forward(self, x: torch.Tensor, neighbor_indices: torch.Tensor) -> torch.Tensor:
        h1 = self.gcn1(x, neighbor_indices)
        h2 = self.gcn2(h1, neighbor_indices)
        return F.normalize(h2, p=2, dim=-1)

    def predict_root_cause_scores(self, node_embeddings: torch.Tensor) -> torch.Tensor:
        scores = self.rca_head(node_embeddings).squeeze(-1)
        return torch.sigmoid(scores)

    @staticmethod
    def build_neighbor_indices(node_order: List[str], graph: IncidentGraph, max_neighbors: int = 10) -> torch.Tensor:
        node_map = {name: i for i, name in enumerate(node_order)}
        n = len(node_order)
        res = torch.full((n, max_neighbors), -1, dtype=torch.long)

        for i, u in enumerate(node_order):
            if graph.graph.has_node(u):
                neighbors = list(graph.graph.neighbors(u))
                valid = [node_map[v] for v in neighbors if v in node_map][:max_neighbors]
                for j, n_idx in enumerate(valid):
                    res[i, j] = n_idx

        return res
