"""
Patch.ai — CLI Main Entrypoint
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import click
from rich.console import Console
from cli.commands import scan_cmd, diagnose_cmd

console = Console()


@click.group()
@click.version_option(version="0.1.0", prog_name="patch-ai")
def main():
    """Patch.ai — Autonomous Reliability & Self-Healing AI Engine."""
    pass


main.add_command(scan_cmd, name="scan")
main.add_command(diagnose_cmd, name="diagnose")


if __name__ == "__main__":
    main()
