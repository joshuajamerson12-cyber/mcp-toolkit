"""CLI entry point for MCP Toolkit."""
import click
from pathlib import Path
from rich.console import Console
from rich.table import Table

from mcp_toolkit import __version__

console = Console()


@click.group()
@click.version_option(version=__version__)
def main():
    """MCP Toolkit — build, validate, and debug MCP servers."""


@main.command()
@click.argument("name")
@click.option("--output", "-o", default=".", help="Output directory", type=click.Path())
def init(name: str, output: str):
    """Scaffold a new MCP server project.

    Example: mcp-toolkit init my-server
    """
    from mcp_toolkit.scaffold import scaffold_server

    output_dir = Path(output)
    console.print(f"[bold]Scaffolding MCP server:[/] {name}")

    try:
        project_dir = scaffold_server(name, output_dir)
        console.print(f"[green]✓[/] Created: {project_dir}")
        console.print("\n[bold]Next steps:[/]")
        console.print(f"  cd {project_dir.name}")
        console.print("  pip install -r requirements.txt")
        console.print("  python server.py")
    except Exception as e:
        console.print(f"[red]Error:[/] {e}")
        raise SystemExit(1)


@main.command()
@click.argument("manifest", default="manifest.json", type=click.Path())
def validate(manifest: str):
    """Validate an MCP server manifest.json file.

    Example: mcp-toolkit validate ./manifest.json
    """
    from mcp_toolkit.validator import validate_manifest

    console.print(f"[bold]Validating:[/] {manifest}")
    result = validate_manifest(manifest)

    if result.errors:
        for err in result.errors:
            console.print(f"  [red]✗[/] {err}")
    if result.warnings:
        for warn in result.warnings:
            console.print(f"  [yellow]⚠[/] {warn}")

    if result.valid:
        console.print(f"[green]✓ Valid[/] — {len(result.warnings)} warning(s)")
    else:
        console.print(f"[red]✗ Invalid[/] — {len(result.errors)} error(s)")
        raise SystemExit(1)


@main.command()
def inspect():
    """Inspect a running MCP server (v0.2 — coming soon)."""
    console.print("[yellow]inspect is a v0.2 feature — not yet implemented.[/]")
    console.print("Track: https://github.com/joshuajamerson12-cyber/mcp-toolkit")


if __name__ == "__main__":
    main()
