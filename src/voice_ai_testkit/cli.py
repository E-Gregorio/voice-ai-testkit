"""voicetest CLI entry point."""

from __future__ import annotations

import asyncio

import click
from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn, TimeElapsedColumn
from rich.table import Table

from . import __version__
from .metrics import build_report
from .providers import build_provider
from .runner import run_stress

console = Console()


@click.group()
@click.version_option(__version__, prog_name="voicetest")
def main() -> None:
    """voice-ai-testkit · stress testing for Voice AI agents."""


@main.command()
@click.option("--provider", type=click.Choice(["mock", "elevenlabs"]),
              default="mock", show_default=True,
              help="Voice AI provider to test.")
@click.option("--agent-id", default=None,
              help="Agent ID (required for elevenlabs).")
@click.option("--concurrent", type=int, default=5, show_default=True,
              help="Concurrent in-flight requests.")
@click.option("--requests", "total_requests", type=int, default=20,
              show_default=True, help="Total number of requests to send.")
@click.option("--payload", default="Hola, esto es una prueba de carga.",
              show_default=True, help="Text payload sent to the agent.")
def stress(provider: str, agent_id: str, concurrent: int,
           total_requests: int, payload: str) -> None:
    """Run a stress test against a provider."""
    console.print(
        f"[bold]voice-ai-testkit[/bold] · stress test · provider=[cyan]{provider}[/cyan]\n"
    )

    try:
        prov = build_provider(provider, agent_id=agent_id)
    except (ValueError, RuntimeError) as exc:
        console.print(f"[red]Error:[/red] {exc}")
        raise SystemExit(1)

    with Progress(
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("{task.completed}/{task.total}"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("Stressing", total=total_requests)

        def on_progress(done: int, total: int) -> None:
            progress.update(task, completed=done)

        result = asyncio.run(run_stress(
            provider=prov,
            total_requests=total_requests,
            concurrent=concurrent,
            payload=payload,
            on_progress=on_progress,
        ))

    report = build_report(result.latencies_ms)
    total = len(result.responses)

    table = Table(title="Latency", show_header=True, header_style="bold")
    table.add_column("metric", style="cyan", no_wrap=True)
    table.add_column("value", justify="right")
    table.add_row("p50", f"{report.p50:.0f} ms")
    table.add_row("p90", f"{report.p90:.0f} ms")
    table.add_row("p99", f"{report.p99:.0f} ms")
    table.add_row("max", f"{report.max_ms:.0f} ms")
    table.add_row("min", f"{report.min_ms:.0f} ms")
    table.add_row("avg", f"{report.avg:.0f} ms")
    console.print()
    console.print(table)

    console.print(
        f"\nSuccess [green]{result.success_count}[/green] / {total}  "
        f"({result.success_count / total * 100:.1f} %)"
    )
    console.print(
        f"Errors  [red]{result.fail_count}[/red] / {total}  "
        f"({result.fail_count / total * 100:.1f} %)"
    )
    console.print(f"Elapsed [yellow]{result.elapsed_s:.2f}s[/yellow]\n")


@main.command()
def info() -> None:
    """Show info about voice-ai-testkit."""
    console.print(f"[bold]voice-ai-testkit[/bold] v{__version__}")
    console.print("Open-source toolkit for stress testing Voice AI agents.")
    console.print("Author: Elyer Gregorio Maldonado")
    console.print("Repo:   https://github.com/E-Gregorio/voice-ai-testkit")


if __name__ == "__main__":
    main()
