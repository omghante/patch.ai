"""
Patch.ai — Query Builder
"""

from __future__ import annotations

from parser.scanner import ExceptionRecord


class QueryBuilder:
    """Formats ExceptionRecord instances into natural text query templates."""

    @staticmethod
    def build_query(record: ExceptionRecord) -> str:
        tokens = [record.exception_type, record.message]
        for frame in record.stack_trace:
            tokens.append(frame.file_path)
            tokens.append(frame.function_name)
        return " ".join(tokens)
