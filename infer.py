"""
Patch.ai — Standalone Inference Entry Point

Usage:
    python infer.py /path/to/repo "ZeroDivisionError in calculate_metrics" --top-k 5
"""

from __future__ import annotations

import sys
from pathlib import Path

import click
import torch
import numpy as np
import orjson
from rich.console import Console
from rich.table import Table

from parser.scanner import RepositoryScanner
from parser.import_parser import ImportParser
from parser.file_tree import FileTree
from graph.graph_builder import GraphBuilder
from features.feature_mapper import FeatureMapper
from model.query_encoder import QueryEncoder, QueryVocabulary
from model.retrieval import IncidentRetrievalEngine
from inference.retrieve import InferenceRetriever
from inference.rank import Ranker
from memory.relevance import RelevanceScorer
from memory.context_builder import ContextBuilder
from memory.output_formatter import OutputFormatter

console = Console()


@click.command()
@click.argument("repo_path")
@click.argument("query")
@click.option("--top-k", default=5, help="Number of candidate results")
@click.option("--checkpoint", default="data/checkpoints/model.pt", help="Model checkpoint")
@click.option("--json-output", is_flag=True, help="Output raw JSON")
def infer(
    repo_path: str,
    query: str,
    top_k: int,
    checkpoint: str,
    json_output: bool,
):
    """Query Patch.ai Incident Memory for Root Cause Analysis."""
    root = Path(repo_path).resolve()
    emb_path = Path("data/embeddings")

    # Fallback scanning if embeddings don't exist yet
    scanner = RepositoryScanner(root)
    scan = scanner.scan()
    all_paths = [f.path for f in scan.files]

    if scan.file_count == 0:
        console.print("[red]No source files found in repo. Aborting.[/red]")
        sys.exit(1)

    vocab = QueryVocabulary()
    vocab.build_from_paths(all_paths)

    if (emb_path / "file_embeddings.npy").exists():
        embeddings = np.load(emb_path / "file_embeddings.npy")
        file_paths = orjson.loads((emb_path / "file_paths.json").read_bytes())
    else:
        # Dummy initialization for un-trained state
        file_paths = all_paths
        embeddings = np.random.randn(len(file_paths), 32).astype(np.float32)

    query_encoder = QueryEncoder(vocab_size=vocab.size, embed_dim=32)

    engine = IncidentRetrievalEngine()
    engine.index(file_paths, embeddings)

    retriever = InferenceRetriever(query_encoder, vocab, engine)
    results = retriever.retrieve(query, top_k=top_k * 2)

    imp_parser = ImportParser(root)
    imports = imp_parser.parse_all(all_paths)
    tree = FileTree.from_scan(scan.files)
    mapper = FeatureMapper()
    labels = mapper.map(all_paths, imports)

    builder = GraphBuilder()
    graph = builder.build(scan, imports, tree, {})

    scorer = RelevanceScorer(graph, labels)
    ranker = Ranker(scorer)
    ranked = ranker.rank(results, top_k=top_k)

    ctx_builder = ContextBuilder(graph, labels)
    context = ctx_builder.build(query, ranked, max_files=top_k)

    if json_output:
        fmt = OutputFormatter()
        console.print(fmt.format_pretty(context))
    else:
        console.print(f"\n[bold cyan]Patch.ai Incident Query:[/bold cyan] {query}")
        console.print(f"[bold cyan]Category:[/bold cyan] {context.feature}\n")

        table = Table(title="Predicted Root Cause Files")
        table.add_column("#", style="dim")
        table.add_column("File Path", style="cyan")
        table.add_column("Confidence Score", style="green")

        for i, f in enumerate(context.files):
            score = context.scores.get(f, 0.0)
            table.add_row(str(i + 1), f, f"{score:.4f}")

        console.print(table)

        if context.dependencies:
            console.print(f"\n[bold]Linked Dependencies:[/bold] {', '.join(context.dependencies)}")


if __name__ == "__main__":
    infer()
