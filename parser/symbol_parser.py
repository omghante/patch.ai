"""
Patch.ai — AST Symbol Parser

Extracts classes, functions, methods, and line ranges from Python source files.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Optional


@dataclass
class SymbolInfo:
    name: str
    kind: str  # 'function', 'class', 'method'
    file_path: str
    start_line: int
    end_line: int
    docstring: Optional[str] = None


@dataclass
class FileSymbols:
    file_path: str
    symbols: List[SymbolInfo]


class SymbolVisitor(ast.NodeVisitor):
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.symbols: List[SymbolInfo] = []
        self._class_stack: List[str] = []

    def visit_ClassDef(self, node: ast.ClassDef):
        end_l = getattr(node, "end_lineno", node.lineno)
        self.symbols.append(SymbolInfo(
            name=node.name,
            kind="class",
            file_path=self.file_path,
            start_line=node.lineno,
            end_line=end_l,
            docstring=ast.get_docstring(node)
        ))
        self._class_stack.append(node.name)
        self.generic_visit(node)
        self._class_stack.pop()

    def visit_FunctionDef(self, node: ast.FunctionDef):
        end_l = getattr(node, "end_lineno", node.lineno)
        kind = "method" if self._class_stack else "function"
        qualname = f"{self._class_stack[-1]}.{node.name}" if self._class_stack else node.name

        self.symbols.append(SymbolInfo(
            name=qualname,
            kind=kind,
            file_path=self.file_path,
            start_line=node.lineno,
            end_line=end_l,
            docstring=ast.get_docstring(node)
        ))
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef):
        self.visit_FunctionDef(node)  # type: ignore


class SymbolParser:
    def __init__(self, root_dir: Path | str):
        self.root_dir = Path(root_dir).resolve()

    def parse_file(self, rel_path: str) -> FileSymbols:
        abs_p = self.root_dir / rel_path
        if not abs_p.exists() or not abs_p.suffix == ".py":
            return FileSymbols(file_path=rel_path, symbols=[])

        try:
            content = abs_p.read_text(encoding="utf-8")
            tree = ast.parse(content, filename=str(abs_p))
            visitor = SymbolVisitor(rel_path)
            visitor.visit(tree)
            return FileSymbols(file_path=rel_path, symbols=visitor.symbols)
        except Exception:
            return FileSymbols(file_path=rel_path, symbols=[])

    def parse_all(self, file_paths: List[str]) -> Dict[str, FileSymbols]:
        res: Dict[str, FileSymbols] = {}
        for fp in file_paths:
            res[fp] = self.parse_file(fp)
        return res
