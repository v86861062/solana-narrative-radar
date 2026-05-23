# Solana Narrative Radar — Fortnightly Report

Generated: `2026-05-23T11:07:23.024991+00:00`
Window: last 14 days

## Executive summary

Top emerging narratives: **ai agents** (34.1), **depin** (21.0), **compressed state** (20.2).

## Narrative rankings

### 1. Ai Agents — score 34.1

Metrics: github_velocity=0.491, defi_presence=0.0, social_velocity=0.2, novelty=0.417, source_diversity=0.667, evidence_count=3

Evidence:
- `github` [solana-agent-kit](https://github.com/solana-agent-kit/solana-agent-kit) stars=620
- `github` [sendai](https://github.com/sendaifun/sendai) stars=410
- `social` [ecosystem_kol](local://kol/1) 

### 2. Depin — score 21.0

Metrics: github_velocity=0.189, defi_presence=0.0, social_velocity=0.2, novelty=0.25, source_diversity=0.667, evidence_count=2

Evidence:
- `github` [depin-solana-indexer](https://github.com/example/depin-solana-indexer) stars=132
- `social` [founder_forum](local://forum/3) 

### 3. Compressed State — score 20.2

Metrics: github_velocity=0.237, defi_presence=0.0, social_velocity=0.2, novelty=0.083, source_diversity=0.667, evidence_count=2

Evidence:
- `github` [light-protocol](https://github.com/Lightprotocol/light-protocol) stars=390
- `social` [developer_blog](local://blog/2) 

### 4. Payments — score 20.2

Metrics: github_velocity=0.219, defi_presence=0.294, social_velocity=0.0, novelty=0.0, source_diversity=0.667, evidence_count=2

Evidence:
- `github` [solana-pay-starter](https://github.com/example/solana-pay-starter) stars=260
- `defillama` [Sphere](https://defillama.com/protocol/sphere) tvl=$22,000,000

### 5. Restaking — score 18.6

Metrics: github_velocity=0.0, defi_presence=0.333, social_velocity=0.2, novelty=0.083, source_diversity=0.667, evidence_count=2

Evidence:
- `defillama` [Solayer](https://defillama.com/protocol/solayer) tvl=$210,000,000
- `social` [research_note](local://note/4) 

### 6. Perps — score 10.3

Metrics: github_velocity=0.0, defi_presence=0.349, social_velocity=0.0, novelty=0.0, source_diversity=0.333, evidence_count=1

Evidence:
- `defillama` [Drift](https://defillama.com/protocol/drift) tvl=$530,000,000

## Generated build ideas

### Permissioned Solana Agent Action Layer
- Narrative: **ai agents** (score 34.1)
- Target user: wallets, DAOs, and power users who want AI agents to execute bounded onchain tasks
- MVP scope: policy engine + simulation + signed transaction queue for swaps, claims, and portfolio maintenance
- Why now: Detected score 34.1 with evidence across 2 source types and 3 supporting signals.
- Validation plan: run with 20 agent workflows and measure prevented unsafe actions plus successful automated transactions

### DePIN Proof-of-Work Transparency Dashboard
- Narrative: **depin** (score 21.0)
- Target user: DePIN founders, node operators, and token holders
- MVP scope: device uptime/reward anomaly indexer with Solana reward account reconciliation
- Why now: Detected score 21.0 with evidence across 2 source types and 2 supporting signals.
- Validation plan: detect at least three operator anomalies in public network data

### Compressed App State Starter Kit
- Narrative: **compressed state** (score 20.2)
- Target user: consumer app teams that need cheap high-volume user state on Solana
- MVP scope: SDK, templates, and dashboard for compressed accounts/events with cost comparison versus standard accounts
- Why now: Detected score 20.2 with evidence across 2 source types and 2 supporting signals.
- Validation plan: port one points/loyalty app and show cost reduction at 100k users

### Stablecoin Payment Ops Console
- Narrative: **payments** (score 20.2)
- Target user: internet merchants and freelancers accepting USDC/Solana Pay
- MVP scope: invoice links, settlement monitoring, refund flows, and accounting export
- Why now: Detected score 20.2 with evidence across 2 source types and 2 supporting signals.
- Validation plan: process 50 testnet/mainnet micro-invoices and compare ops time versus manual wallet tracking

### Solana Restaking Risk Registry
- Narrative: **restaking** (score 18.6)
- Target user: stakers, validators, and middleware builders
- MVP scope: registry of AVS/middleware risk assumptions, operator exposure, and slashing conditions
- Why now: Detected score 18.6 with evidence across 2 source types and 2 supporting signals.
- Validation plan: cover top restaking protocols and publish risk diff reports weekly

### Cross-Venue Perps Risk Copilot
- Narrative: **perps** (score 10.3)
- Target user: active traders and treasury managers using Solana perps venues
- MVP scope: position import, liquidation distance alerts, funding monitor, and strategy journal
- Why now: Detected score 10.3 with evidence across 1 source types and 1 supporting signals.
- Validation plan: backtest against public market snapshots and track alert precision
