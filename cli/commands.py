"""
Patch.ai — CLI Commands Definitions
"""

from __future__ import annotations

from pathlib import Path
import click
from rich.console import Console
from rich.table import Table

from parser.scanner import RepositoryScanner, TracebackParser
from parser.import_parser import ImportParser
from parser.symbol_parser import SymbolParser
from parser.file_tree import FileTree
from graph.graph_builder import GraphBuilder
from graph.graph_store import GraphStore
from features.feature_mapper import FeatureMapper

console = Console()


@click.command()
@click.argument("repo_path")
def scan_cmd(repo_path: str):
    """Scan repository and build Incident-Code Graph."""
    root = Path(repo_path).resolve()
    console.print(f"[bold cyan]Patch.ai Scanning Repository:[/bold cyan] {root}")

    scanner = RepositoryScanner(root)
    scan = scanner.scan()
    console.print(f"Found [green]{scan.file_count}[/green] files in {scan.scan_time_ms:.1f}ms")

    imp_parser = ImportParser(root)
    file_paths = [f.path for f in scan.files]
    imports = imp_parser.parse_all(file_paths)

    sym_parser = SymbolParser(root)
    symbols = sym_parser.parse_all(file_paths)

    tree = FileTree.from_scan(scan.files)
    mapper = FeatureMapper()
    labels = mapper.map(file_paths, imports)

    builder = GraphBuilder()
    graph = builder.build(scan, imports, tree, symbols)

    store = GraphStore()
    store.save(graph, "repo_incident_graph")
    console.print(f"[bold green]Graph constructed and saved![/bold green] Nodes: {graph.node_count}, Edges: {graph.edge_count}")


@click.command()
@click.argument("repo_path")
@click.argument("trace_path")
def diagnose_cmd(repo_path: str, trace_path: str):
    """Diagnose a stack trace file and predict root cause."""
    root = Path(repo_path).resolve()
    tpath = Path(trace_path).resolve()

    if not tpath.exists():
        console.print(f"[red]Trace file not found: {tpath}[/red]")
        return

    content = tpath.read_text(encoding="utf-8")
    record = TracebackParser.parse_traceback(content)

    console.print(f"\n[bold red]Incident Detected:[/bold red] {record.exception_type}")
    console.print(f"[bold yellow]Message:[/bold yellow] {record.message}")

    table = Table(title="Stack Trace Frames")
    table.add_column("Frame", style="dim")
    table.add_column("File", style="cyan")
    table.add_column("Line", style="magenta")
    table.add_column("Function", style="green")

    for i, frame in enumerate(record.stack_trace):
        table.add_row(str(i + 1), frame.file_path, str(frame.line_number), frame.function_name)

    console.print(table)
    if record.triggering_file:
        console.print(f"\n[bold green]Predicted Root Cause File:[/bold green] {record.triggering_file}")
