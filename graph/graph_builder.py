"""
Patch.ai — Incident-Code Graph Builder

Constructs heterogeneous NetworkX graph mapping runtime exceptions, stack frames, file nodes, and symbol nodes.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict, Set, Optional
import networkx as nx

from parser.scanner import ScanResult, ExceptionRecord
from parser.symbol_parser import FileSymbols
from parser.import_parser import FileImports
from parser.file_tree import FileTree


@dataclass
class IncidentGraph:
    graph: nx.DiGraph = field(default_factory=nx.DiGraph)

    @property
    def node_count(self) -> int:
        return self.graph.number_of_nodes()

    @property
    def edge_count(self) -> int:
        return self.graph.number_of_edges()


class GraphBuilder:
    """Builds a heterogeneous graph connecting Runtime Incidents ↔ Source Code Files ↔ Symbols."""

    def build(
        self,
        scan: ScanResult,
        imports: Dict[str, FileImports],
        tree: FileTree,
        symbols: Dict[str, FileSymbols],
        incidents: List[ExceptionRecord] | None = None,
    ) -> IncidentGraph:
        g = nx.DiGraph()

        # Add file nodes
        for fe in scan.files:
            g.add_node(fe.path, type="file", size=fe.size_bytes)

        # Add symbol nodes & defined_in edges
        for fp, file_syms in symbols.items():
            for sym in file_syms.symbols:
                sym_id = f"sym:{fp}:{sym.name}"
                g.add_node(sym_id, type="symbol", name=sym.name, kind=sym.kind, start=sym.start_line)
                g.add_edge(sym_id, fp, type="DEFINED_IN")

        # Add import edges
        for fp, fi in imports.items():
            for imp in fi.imports:
                if imp.module:
                    g.add_edge(fp, imp.module, type="DEPENDS_ON")

        # Add incident nodes & TRIGGERED_BY edges
        if incidents:
            for idx, inc in enumerate(incidents):
                inc_id = f"inc:{idx}:{inc.exception_type}"
                g.add_node(inc_id, type="incident", exception=inc.exception_type, msg=inc.message)
                for frame in inc.stack_trace:
                    if g.has_node(frame.file_path):
                        g.add_edge(inc_id, frame.file_path, type="TRIGGERED_BY", line=frame.line_number)

        return IncidentGraph(graph=g)

    def add_incident_record(self, graph: IncidentGraph, record: ExceptionRecord):
        inc_id = f"inc:{record.timestamp}:{record.exception_type}"
        graph.graph.add_node(inc_id, type="incident", exception=record.exception_type, msg=record.message)
        for frame in record.stack_trace:
            if graph.graph.has_node(frame.file_path):
                graph.graph.add_edge(inc_id, frame.file_path, type="TRIGGERED_BY", line=frame.line_number)
