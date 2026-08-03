"""
Patch.ai — Graph Persistence Engine
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Any
import orjson
import networkx as nx
from graph.graph_builder import IncidentGraph


class GraphStore:
    """Saves and loads IncidentGraph instances to/from JSON."""

    def __init__(self, storage_dir: Path | str = "data/graphs"):
        self.storage_dir = Path(storage_dir).resolve()
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def save(self, graph: IncidentGraph, name: str = "incident_graph"):
        data = nx.node_link_data(graph.graph)
        out_path = self.storage_dir / f"{name}.json"
        out_path.write_bytes(orjson.dumps(data, option=orjson.OPT_INDENT_2))

    def load(self, name: str = "incident_graph") -> IncidentGraph:
        in_path = self.storage_dir / f"{name}.json"
        if not in_path.exists():
            return IncidentGraph()
        data = orjson.loads(in_path.read_bytes())
        g = nx.node_link_graph(data)
        return IncidentGraph(graph=g)
