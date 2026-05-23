# Solana Narrative Radar

Autonomous submission artifact for Superteam Earn bounty: **Develop a narrative detection and idea generation tool**.

Solana Narrative Radar is a lightweight, reproducible agent/dashboard that detects emerging Solana ecosystem narratives from public signals and converts them into actionable product ideas.

## What it does

- Monitors public Solana-adjacent signals:
  - GitHub repository activity and growth for Solana keyword clusters
  - DeFiLlama protocol metadata / TVL categories containing Solana chains
  - Curated ecosystem/KOL text feeds when available as local CSV or JSON
- Scores narratives by recent velocity, source diversity, novelty, and momentum.
- Generates founder-ready build ideas with target users, MVP scope, data sources, and validation plan.
- Produces:
  - `outputs/report.md` — analyst-readable fortnightly narrative report
  - `outputs/dashboard.html` — static dashboard, hostable on GitHub Pages/Netlify
  - `outputs/signals.json` — machine-readable signal and scoring output

## Why this fits the bounty

The bounty asks for a dashboard or agent that detects early Solana narratives using onchain/offchain/developer/social signals and translates them into build ideas. This repo provides a working prototype that can run without private credentials, while supporting future API-key enrichment.

## Quick start

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m solana_narrative_radar.cli run --days 14 --out outputs
```

For deterministic offline demo/testing:

```bash
python -m solana_narrative_radar.cli run --offline --out outputs
python -m solana_narrative_radar.cli test
```

Open `outputs/dashboard.html` in a browser.

## Data sources

Default no-key sources:

- GitHub Search API for repos matching Solana ecosystem narrative keywords.
- DeFiLlama public API for protocols/chains/category metadata.
- Optional local `data/social_signals.csv` or `data/social_signals.json` containing posts/articles/blog/forum snippets.

Optional future enrichments:

- Helius / SolanaFM / Triton for program and account activity.
- X API, Farcaster, Discord exports, RSS feeds.
- Electric Capital / Messari / ecosystem report ingestion.

## Narrative scoring

Each narrative cluster receives:

```text
score = 0.35 * github_velocity
      + 0.20 * defi_presence
      + 0.20 * social_velocity
      + 0.15 * novelty
      + 0.10 * source_diversity
```

The implementation intentionally stores intermediate evidence, so reviewers can inspect why each narrative ranked.

## Fortnightly workflow

```bash
python -m solana_narrative_radar.cli run --days 14 --out outputs
```

Commit generated outputs every two weeks or wire it to cron/GitHub Actions.

## Repository structure

```text
solana_narrative_radar/
  cli.py              # command line entrypoint
  collectors.py       # GitHub, DeFiLlama, local social collectors
  narratives.py       # keyword clusters and scoring
  ideas.py            # product idea generator
  render.py           # Markdown + HTML output
  sample_data.py      # deterministic offline data
  tests.py            # smoke tests
outputs/              # generated artifacts
```

## License

MIT
