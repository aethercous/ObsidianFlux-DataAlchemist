from __future__ import annotations
import csv, json
from pathlib import Path

def load_table(path: Path) -> tuple[list[str], list[dict]]:
    if path.suffix.lower() == ".json":
        rows = json.loads(path.read_text())
        if not rows:
            return [], []
        headers = list(rows[0].keys())
        return headers, rows
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        headers = list(reader.fieldnames or [])
    return headers, rows

def write_csv(path: Path, headers: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=headers)
        w.writeheader()
        w.writerows(rows)

def preview(headers: list[str], rows: list[dict], n: int = 5) -> str:
    lines = [",".join(headers)]
    for row in rows[:n]:
        lines.append(",".join(str(row.get(h, "")) for h in headers))
    return "\n".join(lines)
