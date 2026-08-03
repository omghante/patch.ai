"""
Patch.ai — Training Entry Point

End-to-end training pipeline for PatchGNN Incident Root-Cause Model:
  Repository & Logs → Parse → Incident Graph → Feature Vectors → Train GNN → Save Checkpoint & Embeddings

Usage:
    python train.py /path/to/repo --epochs 50 --output data/checkpoints
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

import click
import torch
import numpy as np
import orjson
from rich.console import Console
from rich.table import Table

from parser.scanner import RepositoryScanner
from parser.import_parser import ImportParser
from parser.symbol_parser import SymbolParser
from parser.file_tree import FileTree
from graph.graph_builder import GraphBuilder
from graph.graph_store import GraphStore
from features.feature_mapper import FeatureMapper
from model.embeddings import FeatureVectorBuilder
from model.gnn import PatchGNN
from model.trainer import Trainer, TrainConfig

console = Console()


@click.command()
@click.argument("repo_path")
@click.option("--epochs", default=50, help="Training epochs")
@click.option("--lr", default=0.001, help="Learning rate")
@click.option("--embed-dim", default=32, help="Embedding dimension")
@click.option("--output", "-o", default="data/checkpoints", help="Checkpoint directory")
@click.option("--graph-dir", default="data/graphs", help="Graph storage directory")
def train(
    repo_path: str,
    epochs: int,
    lr: float,
    embed_dim: int,
    output: str,
    graph_dir: str,
):
    """Train Patch.ai PatchGNN model on a repository."""
    start = time.monotonic()
    root = Path(repo_path).resolve()

    console.print(f"\n[bold cyan]Patch.ai Training Pipeline[/bold cyan]")
    console.print(f"Repository: {root}\n")

    # Step 1: Scan
    console.print("[cyan]Step 1/6:[/cyan] Scanning repository files...")
    scanner = RepositoryScanner(root)
    scan = scanner.scan()
    file_paths = [f.path for f in scan.files]
    console.print(f"  Found {scan.file_count} files in {scan.scan_time_ms:.1f}ms")

    if scan.file_count == 0:
        console.print("[red]No source files found. Aborting.[/red]")
        sys.exit(1)

    # Step 2: Parse
    console.print("[cyan]Step 2/6:[/cyan] Parsing imports and AST symbols...")
    imp_parser = ImportParser(root)
    imports = imp_parser.parse_all(file_paths)
    sym_parser = SymbolParser(root)
    symbols = sym_parser.parse_all(file_paths)

    total_imports = sum(len(fi.imports) for fi in imports.values())
    total_symbols = sum(len(fs.symbols) for fs in symbols.values())
    console.print(f"  Imports: {total_imports}, Symbols: {total_symbols}")

    # Step 3: Build Graph
    console.print("[cyan]Step 3/6:[/cyan] Building Incident-Code Graph...")
    tree = FileTree.from_scan(scan.files)
    mapper = FeatureMapper()
    labels = mapper.map(file_paths, imports)
    builder = GraphBuilder()
    graph = builder.build(scan, imports, tree, symbols)
    console.print(f"  Nodes: {graph.node_count}, Edges: {graph.edge_count}")

    # Save graph
    store = GraphStore(graph_dir)
    store.save(graph, "repo_incident_graph")

    # Step 4: Feature Vectors
    console.print("[cyan]Step 4/6:[/cyan] Building feature vectors...")
    entries = {f.path: f for f in scan.files}
    fv_builder = FeatureVectorBuilder(file_paths)
    vectors = fv_builder.build_all(entries, imports, symbols, labels)
    matrix, ordered_paths = fv_builder.to_matrix(vectors)
    features_tensor = torch.tensor(matrix, dtype=torch.float32)
    console.print(f"  Feature matrix shape: {features_tensor.shape}")

    # Step 5: Train GNN
    console.print(f"[cyan]Step 5/6:[/cyan] Training PatchGNN ({epochs} epochs)...")
    model = PatchGNN(input_dim=128, hidden_dim=64, embed_dim=embed_dim)
    config = TrainConfig(epochs=epochs, learning_rate=lr)
    trainer = Trainer(model, config)

    neighbor_indices = PatchGNN.build_neighbor_indices(ordered_paths, graph)
    metrics = trainer.train(features_tensor, graph, ordered_paths)

    if metrics:
        last = metrics[-1]
        console.print(f"  Final loss: {last.loss:.4f}")

    # Step 6: Save
    console.print("[cyan]Step 6/6:[/cyan] Saving model checkpoint & embeddings...")
    ckpt_path = Path(output) / "model.pt"
    trainer.save_checkpoint(ckpt_path)

    model.eval()
    with torch.no_grad():
        embeddings = model(features_tensor, neighbor_indices).numpy()

    emb_path = Path("data/embeddings")
    emb_path.mkdir(parents=True, exist_ok=True)
    np.save(emb_path / "file_embeddings.npy", embeddings)

    (emb_path / "file_paths.json").write_bytes(
        orjson.dumps(ordered_paths, option=orjson.OPT_INDENT_2)
    )

    elapsed = time.monotonic() - start

    # Summary Table
    table = Table(title="Patch.ai Training Complete")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    table.add_row("Files scanned", str(scan.file_count))
    table.add_row("Graph nodes", str(graph.node_count))
    table.add_row("Graph edges", str(graph.edge_count))
    table.add_row("Embed dimension", str(embed_dim))
    table.add_row("Epochs", str(epochs))
    table.add_row("Final loss", f"{metrics[-1].loss:.4f}" if metrics else "N/A")
    table.add_row("Checkpoint", str(ckpt_path))
    table.add_row("Execution time", f"{elapsed:.1f}s")
    console.print(table)


if __name__ == "__main__":
    train()
