"""
Patch.ai — Adjacency Matrix Builder
"""

from __future__ import annotations

from typing import List, Dict, Tuple
import numpy as np
import networkx as nx
from graph.graph_builder import IncidentGraph


class AdjacencyMatrixBuilder:
    """Converts NetworkX IncidentGraph into sparse/dense numpy/torch matrices."""

    @staticmethod
    def build_matrix(graph: IncidentGraph, node_order: List[str]) -> np.ndarray:
        node_map = {name: idx for idx, name in enumerate(node_order)}
        n = len(node_order)
        adj = np.zeros((n, n), dtype=np.float32)

        for u, v, data in graph.graph.edges(data=True):
            if u in node_map and v in node_map:
                weight = data.get("weight", 1.0)
                adj[node_map[u], node_map[v]] = weight
                adj[node_map[v], node_map[u]] = weight  # Symmetric connection

        return adj
