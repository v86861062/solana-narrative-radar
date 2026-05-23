from __future__ import annotations

from datetime import datetime, timedelta, timezone


def sample_signals() -> dict:
    now = datetime.now(timezone.utc)
    def iso(days_ago: int) -> str:
        return (now - timedelta(days=days_ago)).isoformat()

    return {
        "github": [
            {"source": "github", "cluster": "ai agents", "name": "solana-agent-kit", "url": "https://github.com/solana-agent-kit/solana-agent-kit", "stars": 620, "forks": 110, "pushed_at": iso(1), "created_at": iso(80), "description": "AI agent toolkit for Solana actions"},
            {"source": "github", "cluster": "ai agents", "name": "sendai", "url": "https://github.com/sendaifun/sendai", "stars": 410, "forks": 56, "pushed_at": iso(2), "created_at": iso(50), "description": "Autonomous agents for Solana apps"},
            {"source": "github", "cluster": "compressed state", "name": "light-protocol", "url": "https://github.com/Lightprotocol/light-protocol", "stars": 390, "forks": 74, "pushed_at": iso(3), "created_at": iso(400), "description": "ZK compression and compressed account tooling on Solana"},
            {"source": "github", "cluster": "depin", "name": "depin-solana-indexer", "url": "https://github.com/example/depin-solana-indexer", "stars": 132, "forks": 19, "pushed_at": iso(1), "created_at": iso(20), "description": "Indexer for Solana DePIN devices and rewards"},
            {"source": "github", "cluster": "payments", "name": "solana-pay-starter", "url": "https://github.com/example/solana-pay-starter", "stars": 260, "forks": 48, "pushed_at": iso(4), "created_at": iso(260), "description": "Solana Pay and stablecoin checkout examples"},
        ],
        "defillama": [
            {"source": "defillama", "cluster": "restaking", "name": "Solayer", "url": "https://defillama.com/protocol/solayer", "tvl": 210_000_000, "category": "Restaking", "chains": ["Solana"]},
            {"source": "defillama", "cluster": "perps", "name": "Drift", "url": "https://defillama.com/protocol/drift", "tvl": 530_000_000, "category": "Derivatives", "chains": ["Solana"]},
            {"source": "defillama", "cluster": "payments", "name": "Sphere", "url": "https://defillama.com/protocol/sphere", "tvl": 22_000_000, "category": "Payments", "chains": ["Solana"]},
        ],
        "social": [
            {"source": "social", "cluster": "ai agents", "author": "ecosystem_kol", "url": "local://kol/1", "published_at": iso(1), "text": "Solana agents are moving from demos into actual transaction and portfolio workflows."},
            {"source": "social", "cluster": "compressed state", "author": "developer_blog", "url": "local://blog/2", "published_at": iso(2), "text": "Compressed accounts unlock app scale patterns that were too expensive before."},
            {"source": "social", "cluster": "depin", "author": "founder_forum", "url": "local://forum/3", "published_at": iso(5), "text": "DePIN teams need transparent proof dashboards for device uptime and emissions."},
            {"source": "social", "cluster": "restaking", "author": "research_note", "url": "local://note/4", "published_at": iso(3), "text": "Restaking on Solana may create a new security middleware market."},
        ],
    }
