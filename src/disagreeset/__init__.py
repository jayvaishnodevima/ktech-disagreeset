"""Build a small, reproducible regression set from reviewed model disagreements."""

import re
from collections import Counter

LABELS = {"a", "b", "neither", "tie"}


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"\w+", text.casefold()))


def validate(rows: list[dict]) -> list[dict]:
    ids = set()
    unique = set()
    usable = []
    for row in rows:
        identifier = row["id"]
        if identifier in ids:
            raise ValueError(f"duplicate id: {identifier}")
        ids.add(identifier)
        if row["choice"] not in LABELS:
            raise ValueError(f"invalid choice: {identifier}")
        if not all(isinstance(row.get(k), str) and row[k].strip() for k in ("prompt", "a", "b")):
            raise ValueError(f"missing text: {identifier}")
        if row["a"].strip() == row["b"].strip():
            continue
        fingerprint = tuple(row[key].strip().casefold() for key in ("prompt", "a", "b"))
        if fingerprint in unique:
            continue
        unique.add(fingerprint)
        usable.append(row)
    return usable


def _novelty(row: dict, selected: list[dict]) -> float:
    if not selected:
        return 1.0
    tokens = _tokens(row["prompt"])
    return min(1 - len(tokens & other) / len(tokens | other) if tokens | other else 0
               for other in (_tokens(item["prompt"]) for item in selected))


def select(rows: list[dict], budget: int) -> dict:
    if budget < 1:
        raise ValueError("budget must be at least 1")
    usable = validate(rows)
    groups = {}
    for row in usable:
        groups.setdefault(row.get("category") or "uncategorized", []).append(row)
    selected = []
    while len(selected) < min(budget, len(usable)):
        progressed = False
        for category in sorted(groups):
            pool = [r for r in groups[category] if r not in selected]
            if pool and len(selected) < budget:
                chosen = min(pool, key=lambda r: (-_novelty(r, selected), str(r["id"])))
                selected.append(chosen)
                progressed = True
        if not progressed:
            break
    counts = Counter(row.get("category") or "uncategorized" for row in selected)
    return {"input_count": len(rows), "usable_count": len(usable), "budget": budget,
            "selected_count": len(selected), "category_counts": dict(sorted(counts.items())),
            "selected": selected}
