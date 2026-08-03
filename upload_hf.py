"""
Patch.ai — Hugging Face Model Publisher

Uploads trained PatchGNN model checkpoints, embeddings, and model card
to Hugging Face Hub (e.g. omghante/patch.ai).

Usage:
    python upload_hf.py --repo-id omghante/patch.ai --token $HF_TOKEN
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

import click
from rich.console import Console

try:
    from huggingface_hub import HfApi, create_repo  # type: ignore
except ImportError:
    HfApi = None  # type: ignore
    create_repo = None  # type: ignore

console = Console()

MODEL_CARD_TEMPLATE = """---
language:
- en
license: mit
tags:
- gnn
- self-healing
- root-cause-analysis
- graph-neural-network
- sre
- aiops
- pytorch
datasets:
- custom-incident-code-graph
pipeline_tag: feature-extraction
---

# Patch.ai — Checkpoint (v1)

**Patch.ai** is a lightweight (~50K parameters) Graph Neural Network (`PatchGNN`) that learns incident-to-code dependency embeddings and performs Root Cause Analysis (RCA) for runtime crashes.

## Model Properties

| Property | Detail |
|---|---|
| **Architecture** | 2-Hop Graph Convolutional Network (PatchGNN) + Projection Head |
| **Parameters** | ~50,000 (CPU-friendly) |
| **Input Feature Dim** | 128 (file size, imports, AST symbols, error vector features) |
| **Embedding Dim** | 32 (L2-normalized for cosine similarity search) |
| **Training Objective** | Incident-to-Symbol Root Cause Localization via Contrastive Loss |

## Quick Usage

```python
import torch
from model.gnn import PatchGNN

# Initialize PatchGNN model
model = PatchGNN(input_dim=128, hidden_dim=64, embed_dim=32)

# Load checkpoint weights
checkpoint = torch.load("model.pt", map_location="cpu", weights_only=True)
model.load_state_dict(checkpoint)
model.eval()

print("PatchGNN model loaded successfully!")
```

## Files in Repository

- `model.pt`: Trained PyTorch PatchGNN model state dict (~200KB).
- `file_embeddings.npy`: Precomputed 32-dim L2-normalized file embeddings matrix.
- `default.ini`: Model & training hyperparameters config.

## Repository & Documentation

- GitHub Repository: [https://github.com/om-ghante/patch.ai](https://github.com/om-ghante/patch.ai)
- License: MIT
"""


@click.command()
@click.option("--repo-id", default="omghante/patch.ai", help="HuggingFace model repository ID")
@click.option("--token", default=None, help="HuggingFace API token (or set HF_TOKEN env var)")
@click.option("--ckpt-path", default="data/checkpoints/model.pt", help="Path to trained model.pt")
@click.option("--emb-path", default="data/embeddings/file_embeddings.npy", help="Path to file_embeddings.npy")
@click.option("--config-path", default="configs/default.ini", help="Path to default.ini")
@click.option("--private", is_flag=True, help="Set HF repository to private")
def upload(repo_id: str, token: str | None, ckpt_path: str, emb_path: str, config_path: str, private: bool):
    """Upload model checkpoint and metadata to HuggingFace Hub."""
    if HfApi is None or create_repo is None:
        console.print("[red]huggingface_hub is required. Run `pip install huggingface_hub`.[/red]")
        sys.exit(1)

    hf_token = token or os.getenv("HF_TOKEN")
    api = HfApi(token=hf_token)

    console.print(f"\n[bold cyan]Patch.ai — HuggingFace Deployment[/bold cyan]")
    console.print(f"Target Repo: [green]{repo_id}[/green]\n")

    # Step 1: Create repo if it doesn't exist
    try:
        url = create_repo(repo_id=repo_id, token=hf_token, repo_type="model", exist_ok=True, private=private)
        console.print(f"[green]✓ Repository ready at:[/green] {url}")
    except Exception as e:
        console.print(f"[yellow]Repo status check: {e}[/yellow]")

    # Step 2: Stage files for upload in a staging directory
    staging_dir = Path("data/hf_staging")
    staging_dir.mkdir(parents=True, exist_ok=True)

    files_staged = 0

    ckpt_file = Path(ckpt_path)
    if ckpt_file.exists():
        shutil.copy(ckpt_file, staging_dir / "model.pt")
        console.print("[green]✓ Staged model.pt[/green]")
        files_staged += 1
    else:
        console.print(f"[yellow]Warning: {ckpt_file} not found. Run `python train.py` first to generate model weights.[/yellow]")

    emb_file = Path(emb_path)
    if emb_file.exists():
        shutil.copy(emb_file, staging_dir / "file_embeddings.npy")
        console.print("[green]✓ Staged file_embeddings.npy[/green]")
        files_staged += 1

    cfg_file = Path(config_path)
    if cfg_file.exists():
        shutil.copy(cfg_file, staging_dir / "default.ini")
        console.print("[green]✓ Staged default.ini[/green]")
        files_staged += 1

    # Stage Model Card README.md
    (staging_dir / "README.md").write_text(MODEL_CARD_TEMPLATE, encoding="utf-8")
    console.print("[green]✓ Staged Model Card README.md[/green]")

    if files_staged == 0:
        console.print("[red]Error: No model checkpoint or embedding files found to upload. Train a model first.[/red]")
        sys.exit(1)

    # Step 3: Upload folder in a single atomic commit
    try:
        console.print(f"\nUploading staged files to Hugging Face Hub ([green]{repo_id}[/green])...")
        api.upload_folder(
            folder_path=str(staging_dir),
            repo_id=repo_id,
            repo_type="model",
            commit_message="feat: deploy Patch.ai PatchGNN model checkpoint and embeddings",
        )
        console.print(f"\n[bold green]Deployment complete![/bold green] View your model at: https://huggingface.co/{repo_id}\n")
    except Exception as e:
        console.print(f"[red]Failed to upload to Hugging Face: {e}[/red]")
        console.print("[yellow]Hint: Ensure your HF_TOKEN has write access to the target repository.[/yellow]")
        sys.exit(1)
    finally:
        if staging_dir.exists():
            shutil.rmtree(staging_dir)


if __name__ == "__main__":
    upload()
