from __future__ import annotations

import csv
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote

import requests

from .sample_data import sample_signals


GITHUB_CLUSTERS = {
    "ai agents": ["solana agent", "solana ai agent", "solana agent kit"],
    "compressed state": ["solana compression", "compressed nft solana", "light protocol solana"],
    "depin": ["solana depin", "depin solana"],
    "payments": ["solana pay", "solana stablecoin payment"],
    "perps": ["solana perps", "solana derivatives"],
    "restaking": ["solana restaking", "solana avs"],
    "consumer apps": ["solana mobile", "solana consumer app"],
}


class CollectorError(RuntimeError):
    pass


def _get_json(url: str, timeout: int = 20, headers: dict[str, str] | None = None) -> Any:
    resp = requests.get(url, timeout=timeout, headers=headers or {"User-Agent": "solana-narrative-radar/0.1"})
    resp.raise_for_status()
    return resp.json()


def collect_github(days: int = 14, max_per_query: int = 8) -> list[dict[str, Any]]:
    since = (datetime.now(timezone.utc) - timedelta(days=days)).date().isoformat()
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "solana-narrative-radar/0.1"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    out: list[dict[str, Any]] = []
    for cluster, queries in GITHUB_CLUSTERS.items():
        for q in queries[:2]:
            query = quote(f'{q} pushed:>={since}')
            url = f"https://api.github.com/search/repositories?q={query}&sort=updated&order=desc&per_page={max_per_query}"
            try:
                data = _get_json(url, headers=headers)
            except Exception:
                continue
            for item in data.get("items", []):
                out.append({
                    "source": "github",
                    "cluster": cluster,
                    "name": item.get("full_name") or item.get("name"),
                    "url": item.get("html_url"),
                    "stars": item.get("stargazers_count", 0),
                    "forks": item.get("forks_count", 0),
                    "pushed_at": item.get("pushed_at"),
                    "created_at": item.get("created_at"),
                    "description": item.get("description") or "",
                })
    # de-duplicate by URL while preserving cluster evidence
    seen = set()
    deduped = []
    for row in out:
        key = (row.get("url"), row.get("cluster"))
        if key not in seen:
            seen.add(key)
            deduped.append(row)
    return deduped


def collect_defillama() -> list[dict[str, Any]]:
    try:
        protocols = _get_json("https://api.llama.fi/protocols")
    except Exception:
        return []
    out = []
    for p in protocols:
        chains = p.get("chains") or []
        chain_text = " ".join(str(c).lower() for c in chains)
        desc_text = " ".join(str(p.get(k, "")).lower() for k in ["name", "category", "description", "slug"])
        if "solana" not in chain_text and "solana" not in desc_text:
            continue
        category = (p.get("category") or "").lower()
        if category in {"cex", "chain"}:
            continue
        cluster = "defi"
        if "derivative" in category or "perp" in desc_text:
            cluster = "perps"
        elif "liquid staking" in category or "restaking" in desc_text:
            cluster = "restaking"
        elif "payment" in category or "pay" in desc_text or "stable" in desc_text:
            cluster = "payments"
        elif "depin" in desc_text:
            cluster = "depin"
        out.append({
            "source": "defillama",
            "cluster": cluster,
            "name": p.get("name"),
            "url": f"https://defillama.com/protocol/{p.get('slug')}" if p.get("slug") else None,
            "tvl": p.get("tvl") or 0,
            "category": p.get("category") or "",
            "chains": chains,
        })
    return sorted(out, key=lambda x: x.get("tvl", 0), reverse=True)[:80]


def collect_local_social(data_dir: str | Path = "data") -> list[dict[str, Any]]:
    data_dir = Path(data_dir)
    records: list[dict[str, Any]] = []
    json_path = data_dir / "social_signals.json"
    csv_path = data_dir / "social_signals.csv"
    if json_path.exists():
        records.extend(json.loads(json_path.read_text()))
    if csv_path.exists():
        with csv_path.open(newline="") as fh:
            records.extend(dict(row) for row in csv.DictReader(fh))
    for row in records:
        text = " ".join(str(row.get(k, "")).lower() for k in ["text", "title", "cluster"])
        if not row.get("cluster"):
            row["cluster"] = infer_cluster(text)
        row["source"] = row.get("source") or "social"
    return records


def infer_cluster(text: str) -> str:
    text = text.lower()
    if any(w in text for w in ["agent", "ai"]):
        return "ai agents"
    if any(w in text for w in ["compressed", "compression", "zk"]):
        return "compressed state"
    if "depin" in text:
        return "depin"
    if any(w in text for w in ["payment", "pay", "stablecoin"]):
        return "payments"
    if any(w in text for w in ["perp", "derivative"]):
        return "perps"
    if any(w in text for w in ["restaking", "avs"]):
        return "restaking"
    return "general"


def collect_all(days: int = 14, offline: bool = False, data_dir: str | Path = "data") -> dict[str, list[dict[str, Any]]]:
    if offline:
        return sample_signals()
    signals = {
        "github": collect_github(days=days),
        "defillama": collect_defillama(),
        "social": collect_local_social(data_dir),
    }
    sample = sample_signals()
    # Public APIs can be rate-limited or unavailable in cron. Preserve a useful
    # reproducible dashboard by filling missing source families with sample
    # evidence, while keeping live data whenever it is available.
    for key in ["github", "defillama", "social"]:
        if not signals.get(key):
            signals[key] = sample[key]
    return signals
