"""
Patch.ai — Incident Clustering Engine
"""

from __future__ import annotations

import hashlib
from typing import List, Dict
from parser.scanner import ExceptionRecord


class CrashClusterer:
    """Fingerprints and groups recurring stack traces into unique Incident Clusters."""

    @staticmethod
    def fingerprint(record: ExceptionRecord) -> str:
        raw = f"{record.exception_type}:"
        for frame in record.stack_trace:
            raw += f"{frame.file_path}:{frame.function_name};"
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]

    @classmethod
    def cluster_incidents(cls, records: List[ExceptionRecord]) -> Dict[str, List[ExceptionRecord]]:
        clusters: Dict[str, List[ExceptionRecord]] = {}
        for r in records:
            fp = cls.fingerprint(r)
            clusters.setdefault(fp, []).append(r)
        return clusters
