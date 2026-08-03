"""
Patch.ai — Synthetic Crash Generator
"""

from __future__ import annotations

import random
from typing import List, Dict, Any


class SyntheticCrashGenerator:
    """Generates synthetic crash traces paired with target root cause files for GNN training."""

    EXCEPTION_TYPES = [
        "NullPointerException", "ZeroDivisionError", "KeyError",
        "IndexError", "AttributeError", "TypeError", "ConnectionError"
    ]

    FUNCTIONS = [
        "calculate_metrics", "process_payment", "parse_json",
        "fetch_user_profile", "execute_query", "render_template"
    ]

    @classmethod
    def generate_samples(cls, file_paths: List[str], count: int = 100) -> List[Dict[str, Any]]:
        samples: List[Dict[str, Any]] = []
        if not file_paths:
            file_paths = ["src/main.py", "src/utils.py", "src/db.py", "src/api.py"]

        for i in range(count):
            exc = random.choice(cls.EXCEPTION_TYPES)
            fn = random.choice(cls.FUNCTIONS)
            target_file = random.choice(file_paths)
            line_no = random.randint(10, 250)

            trace_text = f'Traceback (most recent call last):\n  File "{target_file}", line {line_no}, in {fn}\n    res = 1 / 0\n{exc}: synthetic incident execution failure'

            samples.append({
                "id": f"inc-{i+1:04d}",
                "exception_type": exc,
                "target_file": target_file,
                "line_number": line_no,
                "function_name": fn,
                "trace_text": trace_text,
            })

        return samples
