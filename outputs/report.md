# Solana Narrative Radar — Fortnightly Report

Generated: `2026-05-23T10:22:41.625422+00:00`
Window: last 14 days

## Executive summary

Top emerging narratives: **payments** (34.3), **ai agents** (34.1), **restaking** (31.9).

## Narrative rankings

### 1. Payments — score 34.3

Metrics: github_velocity=0.219, defi_presence=1.0, social_velocity=0.0, novelty=0.0, source_diversity=0.667, evidence_count=7

Evidence:
- `github` [solana-pay-starter](https://github.com/example/solana-pay-starter) stars=260
- `defillama` [Solstice USX](https://defillama.com/protocol/solstice-usx) tvl=$401,208,892
- `defillama` [OnRe](https://defillama.com/protocol/onre) tvl=$183,037,770
- `defillama` [Theo Network thBill](https://defillama.com/protocol/theo-network-thbill) tvl=$114,757,467
- `defillama` [RockawayX](https://defillama.com/protocol/rockawayx) tvl=$107,140,490

### 2. Ai Agents — score 34.1

Metrics: github_velocity=0.491, defi_presence=0.0, social_velocity=0.2, novelty=0.417, source_diversity=0.667, evidence_count=3

Evidence:
- `github` [solana-agent-kit](https://github.com/solana-agent-kit/solana-agent-kit) stars=620
- `github` [sendai](https://github.com/sendaifun/sendai) stars=410
- `social` [ecosystem_kol](local://kol/1) 

### 3. Restaking — score 31.9

Metrics: github_velocity=0.0, defi_presence=1.0, social_velocity=0.2, novelty=0.083, source_diversity=0.667, evidence_count=20

Evidence:
- `defillama` [Lido](https://defillama.com/protocol/lido) tvl=$17,972,175,014
- `defillama` [Sanctum Validator LSTs](https://defillama.com/protocol/sanctum-validator-lsts) tvl=$1,167,269,959
- `defillama` [Binance Staked SOL](https://defillama.com/protocol/binance-staked-sol) tvl=$904,028,472
- `defillama` [Jito Liquid Staking](https://defillama.com/protocol/jito-liquid-staking) tvl=$807,063,646
- `defillama` [Jupiter Staked SOL](https://defillama.com/protocol/jupiter-staked-sol) tvl=$790,103,524

### 4. Defi — score 23.3

Metrics: github_velocity=0.0, defi_presence=1.0, social_velocity=0.0, novelty=0.0, source_diversity=0.333, evidence_count=50

Evidence:
- `defillama` [BlackRock BUIDL](https://defillama.com/protocol/blackrock-buidl) tvl=$3,054,831,569
- `defillama` [Ondo Yield Assets](https://defillama.com/protocol/ondo-yield-assets) tvl=$2,690,904,599
- `defillama` [Steakhouse Financial](https://defillama.com/protocol/steakhouse-financial) tvl=$2,131,939,168
- `defillama` [Maple](https://defillama.com/protocol/maple) tvl=$1,909,221,489
- `defillama` [Portal](https://defillama.com/protocol/portal) tvl=$1,853,292,831

### 5. Perps — score 23.3

Metrics: github_velocity=0.0, defi_presence=1.0, social_velocity=0.0, novelty=0.0, source_diversity=0.333, evidence_count=5

Evidence:
- `defillama` [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) tvl=$655,426,860
- `defillama` [Aster Bridge](https://defillama.com/protocol/aster-bridge) tvl=$588,693,378
- `defillama` [StandX Bridge](https://defillama.com/protocol/standx-bridge) tvl=$48,774,483
- `defillama` [GMTrade](https://defillama.com/protocol/gmtrade) tvl=$39,471,587
- `defillama` [Pacifica](https://defillama.com/protocol/pacifica) tvl=$29,839,433

### 6. Depin — score 21.0

Metrics: github_velocity=0.189, defi_presence=0.0, social_velocity=0.2, novelty=0.25, source_diversity=0.667, evidence_count=2

Evidence:
- `github` [depin-solana-indexer](https://github.com/example/depin-solana-indexer) stars=132
- `social` [founder_forum](local://forum/3) 

### 7. Compressed State — score 20.2

Metrics: github_velocity=0.237, defi_presence=0.0, social_velocity=0.2, novelty=0.083, source_diversity=0.667, evidence_count=2

Evidence:
- `github` [light-protocol](https://github.com/Lightprotocol/light-protocol) stars=390
- `social` [developer_blog](local://blog/2) 

## Generated build ideas

### Stablecoin Payment Ops Console
- Narrative: **payments** (score 34.3)
- Target user: internet merchants and freelancers accepting USDC/Solana Pay
- MVP scope: invoice links, settlement monitoring, refund flows, and accounting export
- Why now: Detected score 34.3 with evidence across 2 source types and 7 supporting signals.
- Validation plan: process 50 testnet/mainnet micro-invoices and compare ops time versus manual wallet tracking

### Permissioned Solana Agent Action Layer
- Narrative: **ai agents** (score 34.1)
- Target user: wallets, DAOs, and power users who want AI agents to execute bounded onchain tasks
- MVP scope: policy engine + simulation + signed transaction queue for swaps, claims, and portfolio maintenance
- Why now: Detected score 34.1 with evidence across 2 source types and 3 supporting signals.
- Validation plan: run with 20 agent workflows and measure prevented unsafe actions plus successful automated transactions

### Solana Restaking Risk Registry
- Narrative: **restaking** (score 31.9)
- Target user: stakers, validators, and middleware builders
- MVP scope: registry of AVS/middleware risk assumptions, operator exposure, and slashing conditions
- Why now: Detected score 31.9 with evidence across 2 source types and 20 supporting signals.
- Validation plan: cover top restaking protocols and publish risk diff reports weekly

### Defi Signal Explorer
- Narrative: **defi** (score 23.3)
- Target user: Solana founders and ecosystem teams
- MVP scope: curated dashboard and alerting workflow around the detected signal
- Why now: Detected score 23.3 with evidence across 1 source types and 50 supporting signals.
- Validation plan: interview five target users and measure weekly retained usage

### Cross-Venue Perps Risk Copilot
- Narrative: **perps** (score 23.3)
- Target user: active traders and treasury managers using Solana perps venues
- MVP scope: position import, liquidation distance alerts, funding monitor, and strategy journal
- Why now: Detected score 23.3 with evidence across 1 source types and 5 supporting signals.
- Validation plan: backtest against public market snapshots and track alert precision

### DePIN Proof-of-Work Transparency Dashboard
- Narrative: **depin** (score 21.0)
- Target user: DePIN founders, node operators, and token holders
- MVP scope: device uptime/reward anomaly indexer with Solana reward account reconciliation
- Why now: Detected score 21.0 with evidence across 2 source types and 2 supporting signals.
- Validation plan: detect at least three operator anomalies in public network data
