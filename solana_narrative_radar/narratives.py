from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone
from math import log10
from typing import Any


def _days_old(date_s: str | None) -> float:
    if not date_s:
        return 365.0
    try:
        dt = datetime.fromisoformat(date_s.replace("Z", "+00:00"))
        return max(0.0, (datetime.now(timezone.utc) - dt).total_seconds() / 86400)
    except Exception:
        return 365.0


def normalize(value: float, cap: float) -> float:
    if cap <= 0:
        return 0.0
    return max(0.0, min(1.0, value / cap))


def score_narratives(signals: dict[str, list[dict[str, Any]]], days: int = 14) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rows in signals.values():
        for row in rows:
            grouped[row.get("cluster") or "general"].append(row)

    narratives = []
    for cluster, rows in grouped.items():
        sources = {r.get("source", "unknown") for r in rows}
        github_rows = [r for r in rows if r.get("source") == "github"]
        defi_rows = [r for r in rows if r.get("source") == "defillama"]
        social_rows = [r for r in rows if r.get("source") == "social"]

        github_velocity = sum((log10(1 + r.get("stars", 0)) + 0.3 * log10(1 + r.get("forks", 0))) * (1.5 if _days_old(r.get("pushed_at")) <= days else 0.5) for r in github_rows)
        github_velocity = normalize(github_velocity, 20)

        defi_presence = normalize(sum(log10(1 + float(r.get("tvl") or 0)) for r in defi_rows), 25)
        social_velocity = normalize(len(social_rows) + sum(1 for r in social_rows if _days_old(r.get("published_at")) <= days), 10)
        new_repos = sum(1 for r in github_rows if _days_old(r.get("created_at")) <= 120)
        novelty = normalize(new_repos + 0.5 * len(social_rows), 6)
        source_diversity = normalize(len(sources), 3)

        score = round(100 * (0.35 * github_velocity + 0.20 * defi_presence + 0.20 * social_velocity + 0.15 * novelty + 0.10 * source_diversity), 1)
        narratives.append({
            "cluster": cluster,
            "score": score,
            "metrics": {
                "github_velocity": round(github_velocity, 3),
                "defi_presence": round(defi_presence, 3),
                "social_velocity": round(social_velocity, 3),
                "novelty": round(novelty, 3),
                "source_diversity": round(source_diversity, 3),
                "evidence_count": len(rows),
            },
            "evidence": sorted(rows, key=lambda r: (r.get("source") != "github", -(r.get("stars", 0) or r.get("tvl", 0) or 0)))[:8],
        })
    return sorted(narratives, key=lambda n: n["score"], reverse=True)
