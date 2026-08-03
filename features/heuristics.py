"""
Patch.ai — RCA Heuristics Engine
"""

from __future__ import annotations

from typing import List, Dict
from parser.scanner import ExceptionRecord


class RCAHeuristics:
    """Calculates heuristic risk scores for candidate root cause code files."""

    COMMON_CRASH_TYPES = {
        "NullPointerException": 0.95,
        "AttributeError": 0.90,
        "KeyError": 0.85,
        "IndexError": 0.85,
        "TypeError": 0.88,
        "ZeroDivisionError": 0.92,
        "FileNotFoundError": 0.70,
        "ConnectionError": 0.75,
        "TimeoutError": 0.80,
    }

    @classmethod
    def score_exception_severity(cls, record: ExceptionRecord) -> float:
        return cls.COMMON_CRASH_TYPES.get(record.exception_type, 0.50)

    @classmethod
    def score_stack_depth_weight(cls, frame_index: int, total_frames: int) -> float:
        if total_frames == 0:
            return 0.5
        # Frames closer to the bottom (where exception crashed) get higher weight
        return 0.3 + 0.7 * (frame_index / total_frames)
