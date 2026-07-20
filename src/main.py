from __future__ import annotations
import json
from pathlib import Path
import typer
from rich import print
from .alchemist import analyze, apply_transforms, propose_transforms
from .io_util import load_table, preview, write_csv

app = typer.Typer()

@app.command("analyze")
def analyze_file(path: Path):
    headers, rows = load_table(path)
    report = analyze(headers, preview(headers, rows))
    print(json.dumps(report, indent=2))

@app.command()
def transform(path: Path, out: Path = typer.Option(Path("output/clean.csv"))):
    headers, rows = load_table(path)
    transforms = propose_transforms(headers, preview(headers, rows))
    print(f"[cyan]Transforms[/cyan] {transforms}")
    cleaned = apply_transforms(rows, transforms)
    write_csv(out, headers, cleaned)
    print(f"[green]Wrote[/green] {out} ({len(cleaned)} rows)")

if __name__ == "__main__":
    app()
