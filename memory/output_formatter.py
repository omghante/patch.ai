"""
Patch.ai — Output Formatter
"""

from __future__ import annotations

import orjson
from memory.context_builder import IncidentContext


class OutputFormatter:
    """Formats IncidentContext into formatted JSON or CLI display tables."""

    def format_pretty(self, context: IncidentContext) -> str:
        data = {
            "query": context.query,
            "feature": context.feature,
            "top_candidates": [
                {"file": f, "score": round(context.scores.get(f, 0.0), 4)}
                for f in context.files
            ],
            "dependencies": context.dependencies,
            "related_features": context.related_features
        }
        return orjson.dumps(data, option=orjson.OPT_INDENT_2).decode("utf-8")
