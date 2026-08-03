"""
Patch.ai — Synthetic Dataset Builder

Usage:
    python train_dataset.py --samples 500 -o data/dataset.json
"""

from __future__ import annotations

from pathlib import Path
import click
import orjson
from rich.console import Console

from dataset.generator import SyntheticCrashGenerator

console = Console()


@click.command()
@click.option("--samples", default=200, help="Number of synthetic incidents")
@click.option("--output", "-o", default="data/dataset.json", help="Output path")
def build_dataset(samples: int, output: str):
    """Generate synthetic incident trace dataset."""
    console.print(f"[bold cyan]Patch.ai Synthetic Incident Dataset Generator[/bold cyan]")

    file_paths = [
        "src/api/payment.py", "src/db/connection.py", "src/models/user.py",
        "src/utils/metrics.py", "src/cli/main.py", "src/services/auth.py"
    ]

    records = SyntheticCrashGenerator.generate_samples(file_paths, count=samples)
    out_path = Path(output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    out_path.write_bytes(orjson.dumps(records, option=orjson.OPT_INDENT_2))
    console.print(f"[bold green]Generated {samples} synthetic incident samples at {out_path}[/bold green]")


if __name__ == "__main__":
    build_dataset()
