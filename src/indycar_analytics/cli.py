from __future__ import annotations

import typer
from rich.console import Console

app = typer.Typer(
    add_completion=False,
    help="Phase 1 CLI seam for local IndyCar analytics workflows.",
    no_args_is_help=True,
)
console = Console()


def _placeholder(command_name: str) -> None:
    console.print(
        f"[yellow]{command_name}[/yellow] is reserved for a later Phase 1 slice."
    )


@app.command()
def ingest() -> None:
    """Reserve the raw-ingestion CLI surface."""
    _placeholder("ingest")


@app.command()
def normalize() -> None:
    """Reserve the normalization CLI surface."""
    _placeholder("normalize")


@app.command("build-marts")
def build_marts() -> None:
    """Reserve the marts build CLI surface."""
    _placeholder("build-marts")


@app.command()
def report() -> None:
    """Reserve the reporting CLI surface."""
    _placeholder("report")


def main() -> None:
    app()
