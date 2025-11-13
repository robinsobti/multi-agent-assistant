"""CLI utility to validate milestone-0 requirements."""

from __future__ import annotations

import sys
from pathlib import Path

import typer

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from ops.diagnostics import collect_checks, overall_status  # noqa: E402

def main() -> None:
    """Run dry-run diagnostics."""
    checks = collect_checks()
    typer.echo("Milestone-0 diagnostics\n-----------------------")
    for check in checks:
        icon = "✅" if check.passed else "❌"
        typer.echo(f"{icon} {check.name}: {check.details}")

    status = overall_status(checks)
    if not status:
        raise typer.Exit(code=1)


if __name__ == "__main__":
    typer.run(main)
