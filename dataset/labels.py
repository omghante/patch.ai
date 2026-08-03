"""
Patch.ai — Label Classifier
"""

from __future__ import annotations

from typing import Dict


class LabelClassifier:
    """Categorizes exceptions into failure classes."""

    CATEGORIES = {
        "NullPointerException": "null_dereference",
        "AttributeError": "null_dereference",
        "KeyError": "data_structure",
        "IndexError": "data_structure",
        "ZeroDivisionError": "math_error",
        "TypeError": "type_mismatch",
        "ConnectionError": "network_failure",
        "TimeoutError": "network_failure",
    }

    @classmethod
    def classify(cls, exception_type: str) -> str:
        return cls.CATEGORIES.get(exception_type, "unknown_error")
