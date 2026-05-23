from __future__ import annotations

from typing import Any

IDEA_TEMPLATES = {
    "ai agents": {
        "title": "Permissioned Solana Agent Action Layer",
        "user": "wallets, DAOs, and power users who want AI agents to execute bounded onchain tasks",
        "mvp": "policy engine + simulation + signed transaction queue for swaps, claims, and portfolio maintenance",
        "validation": "run with 20 agent workflows and measure prevented unsafe actions plus successful automated transactions",
    },
    "compressed state": {
        "title": "Compressed App State Starter Kit",
        "user": "consumer app teams that need cheap high-volume user state on Solana",
        "mvp": "SDK, templates, and dashboard for compressed accounts/events with cost comparison versus standard accounts",
        "validation": "port one points/loyalty app and show cost reduction at 100k users",
    },
    "depin": {
        "title": "DePIN Proof-of-Work Transparency Dashboard",
        "user": "DePIN founders, node operators, and token holders",
        "mvp": "device uptime/reward anomaly indexer with Solana reward account reconciliation",
        "validation": "detect at least three operator anomalies in public network data",
    },
    "payments": {
        "title": "Stablecoin Payment Ops Console",
        "user": "internet merchants and freelancers accepting USDC/Solana Pay",
        "mvp": "invoice links, settlement monitoring, refund flows, and accounting export",
        "validation": "process 50 testnet/mainnet micro-invoices and compare ops time versus manual wallet tracking",
    },
    "perps": {
        "title": "Cross-Venue Perps Risk Copilot",
        "user": "active traders and treasury managers using Solana perps venues",
        "mvp": "position import, liquidation distance alerts, funding monitor, and strategy journal",
        "validation": "backtest against public market snapshots and track alert precision",
    },
    "restaking": {
        "title": "Solana Restaking Risk Registry",
        "user": "stakers, validators, and middleware builders",
        "mvp": "registry of AVS/middleware risk assumptions, operator exposure, and slashing conditions",
        "validation": "cover top restaking protocols and publish risk diff reports weekly",
    },
}


def generate_ideas(narratives: list[dict[str, Any]]) -> list[dict[str, Any]]:
    ideas = []
    for n in narratives[:6]:
        cluster = n["cluster"]
        tpl = IDEA_TEMPLATES.get(cluster, {
            "title": f"{cluster.title()} Signal Explorer",
            "user": "Solana founders and ecosystem teams",
            "mvp": "curated dashboard and alerting workflow around the detected signal",
            "validation": "interview five target users and measure weekly retained usage",
        })
        ideas.append({
            "narrative": cluster,
            "narrative_score": n["score"],
            "title": tpl["title"],
            "target_user": tpl["user"],
            "mvp_scope": tpl["mvp"],
            "validation_plan": tpl["validation"],
            "why_now": f"Detected score {n['score']} with evidence across {n['metrics']['source_diversity'] * 3:.0f} source types and {n['metrics']['evidence_count']} supporting signals.",
        })
    return ideas
