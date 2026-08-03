"""
Patch.ai — Parser Unit Tests
"""

import pytest
from pathlib import Path
from parser.scanner import TracebackParser, RepositoryScanner
from parser.symbol_parser import SymbolParser


def test_traceback_parser():
    sample_trace = """Traceback (most recent call last):
  File "src/main.py", line 42, in process_data
    result = calculate(val)
ZeroDivisionError: division by zero"""

    record = TracebackParser.parse_traceback(sample_trace)
    assert record.exception_type == "ZeroDivisionError"
    assert record.message == "division by zero"
    assert len(record.stack_trace) == 1
    assert record.stack_trace[0].file_path == "src/main.py"
    assert record.stack_trace[0].line_number == 42
    assert record.stack_trace[0].function_name == "process_data"


def test_repository_scanner(tmp_path):
    (tmp_path / "main.py").write_text("print('hello')", encoding="utf-8")
    (tmp_path / "test.txt").write_text("text", encoding="utf-8")

    scanner = RepositoryScanner(tmp_path)
    res = scanner.scan()
    assert res.file_count == 2
