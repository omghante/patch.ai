"""
Patch.ai — Git Diff Tracker
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import List, Dict


class DiffTracker:
    """Tracks recently modified files in git to prioritize root cause candidates."""

    def __init__(self, repo_dir: Path | str):
        self.repo_dir = Path(repo_dir).resolve()

    def get_recent_modified_files(self, commit_count: int = 3) -> List[str]:
        try:
            cmd = ["git", "diff", "--name-only", f"HEAD~{commit_count}", "HEAD"]
            out = subprocess.check_output(cmd, cwd=self.repo_dir, text=True, stderr=subprocess.DEVNULL)
            return [line.strip() for line in out.splitlines() if line.strip()]
        except Exception:
            return []
