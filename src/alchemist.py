from __future__ import annotations
import json
from openai import OpenAI
from .config import OPENAI_API_KEY, OPENAI_MODEL

def analyze(headers: list[str], preview: str) -> dict:
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY missing — see DIRECTIONS.md")
    client = OpenAI(api_key=OPENAI_API_KEY)
    prompt = (
        "Analyze this table preview. Return JSON with keys: "
        "columns (list of {name, inferred_type, issues}), quality_score (0-1), recommendations (list of strings).\n\n"
        f"HEADERS: {headers}\nPREVIEW:\n{preview}"
    )
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are ObsidianFlux DataAlchemist."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,
        response_format={"type": "json_object"},
    )
    return json.loads(resp.choices[0].message.content or "{}")

def propose_transforms(headers: list[str], preview: str) -> list[dict]:
    client = OpenAI(api_key=OPENAI_API_KEY)
    prompt = (
        "Propose simple transforms as JSON {\"transforms\": [{\"op\": \"trim|lower|fillna|drop_empty_rows\", "
        "\"column\": \"optional\", \"value\": \"optional\"}]}. Keep to safe ops only.\n\n"
        f"HEADERS: {headers}\nPREVIEW:\n{preview}"
    )
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are ObsidianFlux DataAlchemist."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,
        response_format={"type": "json_object"},
    )
    return (json.loads(resp.choices[0].message.content or "{}")).get("transforms") or []

def apply_transforms(rows: list[dict], transforms: list[dict]) -> list[dict]:
    out = [dict(r) for r in rows]
    for t in transforms:
        op = (t.get("op") or "").lower()
        col = t.get("column")
        if op == "trim" and col:
            for r in out:
                if col in r and isinstance(r[col], str):
                    r[col] = r[col].strip()
        elif op == "lower" and col:
            for r in out:
                if col in r and isinstance(r[col], str):
                    r[col] = r[col].lower()
        elif op == "fillna" and col:
            val = t.get("value", "")
            for r in out:
                if not str(r.get(col, "")).strip():
                    r[col] = val
        elif op == "drop_empty_rows":
            out = [r for r in out if any(str(v).strip() for v in r.values())]
    return out
