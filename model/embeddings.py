"""
Patch.ai — Feature Vector Builder & Node Embeddings
"""

from __future__ import annotations

from typing import List, Dict, Tuple
import numpy as np
from parser.scanner import FileEntry
from parser.import_parser import FileImports
from parser.symbol_parser import FileSymbols


class FeatureVectorBuilder:
    """Encodes file metadata, imports, symbols, and labels into 128-dim node vectors."""

    def __init__(self, file_paths: List[str], feature_dim: int = 128):
        self.file_paths = file_paths
        self.feature_dim = feature_dim

    def build_all(
        self,
        entries: Dict[str, FileEntry],
        imports: Dict[str, FileImports],
        symbols: Dict[str, FileSymbols],
        labels: Dict[str, str],
    ) -> Dict[str, np.ndarray]:
        vectors: Dict[str, np.ndarray] = {}

        for fp in self.file_paths:
            vec = np.zeros(self.feature_dim, dtype=np.float32)

            # File size feature
            entry = entries.get(fp)
            if entry:
                vec[0] = np.log1p(entry.size_bytes) / 10.0

            # Import count
            fi = imports.get(fp)
            if fi:
                vec[1] = len(fi.imports) / 20.0

            # Symbol count
            fs = symbols.get(fp)
            if fs:
                vec[2] = len(fs.symbols) / 50.0

            # Deterministic hash for file path
            path_hash = hash(fp) % (self.feature_dim - 10)
            vec[10 + path_hash] = 1.0

            vectors[fp] = vec

        return vectors

    def to_matrix(self, vectors: Dict[str, np.ndarray]) -> Tuple[np.ndarray, List[str]]:
        ordered_paths = [fp for fp in self.file_paths if fp in vectors]
        matrix = np.array([vectors[fp] for fp in ordered_paths], dtype=np.float32)
        return matrix, ordered_paths
