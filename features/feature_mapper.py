"""
Patch.ai — Feature Mapper Engine
"""

from __future__ import annotations

from typing import List, Dict
from parser.import_parser import FileImports


class FeatureMapper:
    """Maps source code paths and imports to continuous category labels."""

    def map(self, file_paths: List[str], imports: Dict[str, FileImports]) -> Dict[str, str]:
        labels: Dict[str, str] = {}

        for fp in file_paths:
            low_p = fp.lower()
            if "test" in low_p:
                labels[fp] = "test"
            elif "model" in low_p or "db" in low_p or "schema" in low_p:
                labels[fp] = "data_layer"
            elif "api" in low_p or "route" in low_p or "cli" in low_p:
                labels[fp] = "interface"
            elif "util" in low_p or "helper" in low_p or "parse" in low_p:
                labels[fp] = "utility"
            else:
                labels[fp] = "core"

        return labels
