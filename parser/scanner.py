"""
Patch.ai — Telemetry Log Scanner & Traceback Parser

Scans source code repositories and parses runtime exception stack traces.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Dict, Optional
import pathspec


@dataclass
class StackFrame:
    """Represents a single frame in an exception stack trace."""
    file_path: str
    line_number: int
    function_name: str
    code_line: str = ""


@dataclass
class ExceptionRecord:
    """Represents a parsed runtime exception incident."""
    exception_type: str
    message: str
    stack_trace: List[StackFrame] = field(default_factory=list)
    raw_text: str = ""
    timestamp: float = field(default_factory=time.time)

    @property
    def triggering_file(self) -> Optional[str]:
        if self.stack_trace:
            return self.stack_trace[-1].file_path
        return None

    @property
    def triggering_line(self) -> Optional[int]:
        if self.stack_trace:
            return self.stack_trace[-1].line_number
        return None


@dataclass
class FileEntry:
    path: str
    absolute_path: Path
    size_bytes: int
    modified_time: float


@dataclass
class ScanResult:
    files: List[FileEntry]
    file_count: int
    scan_time_ms: float


class RepositoryScanner:
    """Scans repository source files while respecting .gitignore patterns."""

    def __init__(self, root_dir: Path | str, ignore_patterns: List[str] | None = None):
        self.root_dir = Path(root_dir).resolve()
        self.spec = self._load_gitignore(ignore_patterns)

    def _load_gitignore(self, custom_patterns: List[str] | None) -> pathspec.PathSpec:
        patterns = [
            ".git/", "__pycache__/", "*.pyc", ".venv/", "venv/",
            "node_modules/", "dist/", "build/", ".pytest_cache/"
        ]
        if custom_patterns:
            patterns.extend(custom_patterns)

        gitignore_path = self.root_dir / ".gitignore"
        if gitignore_path.exists():
            try:
                patterns.extend(gitignore_path.read_text(encoding="utf-8").splitlines())
            except Exception:
                pass
        return pathspec.PathSpec.from_lines("gitwildmatch", patterns)

    def scan(self) -> ScanResult:
        start = time.monotonic()
        entries: List[FileEntry] = []

        for p in self.root_dir.rglob("*"):
            if p.is_file():
                rel_path = p.relative_to(self.root_dir).as_posix()
                if not self.spec.match_file(rel_path):
                    try:
                        stat = p.stat()
                        entries.append(FileEntry(
                            path=rel_path,
                            absolute_path=p,
                            size_bytes=stat.st_size,
                            modified_time=stat.st_mtime
                        ))
                    except Exception:
                        continue

        elapsed_ms = (time.monotonic() - start) * 1000.0
        return ScanResult(files=entries, file_count=len(entries), scan_time_ms=elapsed_ms)


class TracebackParser:
    """Parses standard Python stack traces into ExceptionRecord instances."""

    TRACEBACK_HEADER = re.compile(r"Traceback \(most recent call last\):")
    FRAME_PATTERN = re.compile(
        r'File "(?P<file>[^"]+)", line (?P<line>\d+), in (?P<func>\w+)(?:\n\s*(?P<code>.+))?'
    )
    EXCEPTION_PATTERN = re.compile(r"^(?P<type>[A-Za-z_][A-Za-z0-9_.]*):\s*(?P<msg>.*)$")

    @classmethod
    def parse_traceback(cls, text: str) -> ExceptionRecord:
        frames: List[StackFrame] = []
        exc_type = "Exception"
        exc_msg = text.strip().splitlines()[-1] if text.strip() else "Unknown Error"

        lines = text.splitlines()
        i = 0
        while i < len(lines):
            line = lines[i]
            match_frame = re.search(r'File "([^"]+)", line (\d+), in ([^\n]+)', line)
            if match_frame:
                file_p, line_no, func_n = match_frame.groups()
                code_l = ""
                if i + 1 < len(lines) and not lines[i + 1].strip().startswith("File "):
                    code_l = lines[i + 1].strip()
                    i += 1
                frames.append(StackFrame(
                    file_path=file_p,
                    line_number=int(line_no),
                    function_name=func_n,
                    code_line=code_l
                ))
            else:
                match_exc = cls.EXCEPTION_PATTERN.match(line.strip())
                if match_exc:
                    exc_type = match_exc.group("type")
                    exc_msg = match_exc.group("msg")
            i += 1

        return ExceptionRecord(
            exception_type=exc_type,
            message=exc_msg,
            stack_trace=frames,
            raw_text=text
        )
