"""
Patch.ai — Graph Unit Tests
"""

import pytest
from parser.scanner import ScanResult, FileEntry, ExceptionRecord, StackFrame
from graph.graph_builder import GraphBuilder, IncidentGraph


def test_graph_builder():
    scan = ScanResult(
        files=[FileEntry(path="src/api.py", absolute_path=None, size_bytes=100, modified_time=0.0)],
        file_count=1,
        scan_time_ms=1.0
    )

    incidents = [
        ExceptionRecord(
            exception_type="KeyError",
            message="'user_id'",
            stack_trace=[StackFrame(file_path="src/api.py", line_number=15, function_name="get_user")]
        )
    ]

    builder = GraphBuilder()
    graph = builder.build(scan, {}, None, {}, incidents)

    assert graph.node_count >= 2
    assert graph.edge_count >= 1
