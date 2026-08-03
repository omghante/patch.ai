"""
Patch.ai — Directory File Tree Builder
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from parser.scanner import FileEntry


@dataclass
class TreeNode:
    name: str
    is_dir: bool
    path: str
    children: Dict[str, TreeNode] = field(default_factory=dict)


class FileTree:
    """Builds a hierarchical tree from flat file entries."""

    def __init__(self, root_node: TreeNode):
        self.root = root_node

    @classmethod
    def from_scan(cls, files: List[FileEntry]) -> FileTree:
        root = TreeNode(name="", is_dir=True, path="")

        for f in files:
            parts = f.path.split("/")
            curr = root
            accum = ""
            for i, part in enumerate(parts):
                accum = f"{accum}/{part}" if accum else part
                is_last = (i == len(parts) - 1)
                if part not in curr.children:
                    curr.children[part] = TreeNode(
                        name=part,
                        is_dir=not is_last,
                        path=accum
                    )
                curr = curr.children[part]

        return cls(root)
