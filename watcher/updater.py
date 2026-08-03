"""
Patch.ai — Live Graph Updater
"""

from __future__ import annotations

from pathlib import Path
from parser.scanner import TracebackParser
from graph.graph_builder import GraphBuilder, IncidentGraph


class GraphUpdater:
    """Ingests log updates and dynamically updates the Incident Graph."""

    def __init__(self, graph_builder: GraphBuilder):
        self.graph_builder = graph_builder

    def update_from_log_file(self, log_path: Path, graph: IncidentGraph):
        try:
            content = log_path.read_text(encoding="utf-8")
            record = TracebackParser.parse_traceback(content)
            if record.stack_trace:
                self.graph_builder.add_incident_record(graph, record)
        except Exception:
            pass
