"""
Patch.ai — Import Parser

Parses module import statements and dependency linkages between Python files.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Set, Optional


@dataclass
class ImportInfo:
    module: str
    name: Optional[str]
    alias: Optional[str]
    is_relative: bool = False


@dataclass
class FileImports:
    file_path: str
    imports: List[ImportInfo]


class ImportVisitor(ast.NodeVisitor):
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.imports: List[ImportInfo] = []

    def visit_Import(self, node: ast.Import):
        for alias in node.names:
            self.imports.append(ImportInfo(
                module=alias.name,
                name=None,
                alias=alias.asname,
                is_relative=False
            ))

    def visit_ImportFrom(self, node: ast.ImportFrom):
        mod = node.module or ""
        rel = node.level > 0
        for alias in node.names:
            self.imports.append(ImportInfo(
                module=mod,
                name=alias.name,
                alias=alias.asname,
                is_relative=rel
            ))


class ImportParser:
    def __init__(self, root_dir: Path | str):
        self.root_dir = Path(root_dir).resolve()

    def parse_file(self, rel_path: str) -> FileImports:
        abs_p = self.root_dir / rel_path
        if not abs_p.exists() or abs_p.suffix != ".py":
            return FileImports(file_path=rel_path, imports=[])

        try:
            content = abs_p.read_text(encoding="utf-8")
            tree = ast.parse(content, filename=str(abs_p))
            visitor = ImportVisitor(rel_path)
            visitor.visit(tree)
            return FileImports(file_path=rel_path, imports=visitor.imports)
        except Exception:
            return FileImports(file_path=rel_path, imports=[])

    def parse_all(self, file_paths: List[str]) -> Dict[str, FileImports]:
        res: Dict[str, FileImports] = {}
        for fp in file_paths:
            res[fp] = self.parse_file(fp)
        return res
