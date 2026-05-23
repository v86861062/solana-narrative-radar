from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def render_markdown(payload: dict[str, Any]) -> str:
    generated = payload["generated_at"]
    lines = [
        "# Solana Narrative Radar — Fortnightly Report",
        "",
        f"Generated: `{generated}`",
        f"Window: last {payload['days']} days",
        "",
        "## Executive summary",
        "",
    ]
    top = payload["narratives"][:3]
    if top:
        lines.append("Top emerging narratives: " + ", ".join(f"**{n['cluster']}** ({n['score']})" for n in top) + ".")
    else:
        lines.append("No narratives detected; check data source health.")
    lines.extend(["", "## Narrative rankings", ""])
    for idx, n in enumerate(payload["narratives"], 1):
        lines.extend([
            f"### {idx}. {n['cluster'].title()} — score {n['score']}",
            "",
            "Metrics: " + ", ".join(f"{k}={v}" for k, v in n["metrics"].items()),
            "",
            "Evidence:",
        ])
        for ev in n["evidence"][:5]:
            label = ev.get("name") or ev.get("author") or ev.get("title") or ev.get("url") or "signal"
            url = ev.get("url") or ""
            extra = []
            if ev.get("stars") is not None:
                extra.append(f"stars={ev.get('stars')}")
            if ev.get("tvl") is not None:
                extra.append(f"tvl=${ev.get('tvl'):,.0f}")
            lines.append(f"- `{ev.get('source')}` [{label}]({url}) {'; '.join(extra)}")
        lines.append("")
    lines.extend(["## Generated build ideas", ""])
    for idea in payload["ideas"]:
        lines.extend([
            f"### {idea['title']}",
            f"- Narrative: **{idea['narrative']}** (score {idea['narrative_score']})",
            f"- Target user: {idea['target_user']}",
            f"- MVP scope: {idea['mvp_scope']}",
            f"- Why now: {idea['why_now']}",
            f"- Validation plan: {idea['validation_plan']}",
            "",
        ])
    return "\n".join(lines)


def render_html(payload: dict[str, Any]) -> str:
    cards = []
    max_score = max([n["score"] for n in payload["narratives"]] or [1])
    for n in payload["narratives"]:
        width = int(100 * n["score"] / max_score)
        evidence = "".join(
            f"<li><span>{html.escape(str(ev.get('source')))}</span> <a href='{html.escape(str(ev.get('url') or '#'))}'>{html.escape(str(ev.get('name') or ev.get('author') or 'signal'))}</a></li>"
            for ev in n["evidence"][:4]
        )
        cards.append(f"""
        <section class='card'>
          <h2>{html.escape(n['cluster'].title())} <b>{n['score']}</b></h2>
          <div class='bar'><i style='width:{width}%'></i></div>
          <p>{html.escape(json.dumps(n['metrics']))}</p>
          <ul>{evidence}</ul>
        </section>""")
    ideas = "".join(
        f"<article><h3>{html.escape(i['title'])}</h3><p><b>{html.escape(i['narrative'])}</b>: {html.escape(i['mvp_scope'])}</p><p>{html.escape(i['validation_plan'])}</p></article>"
        for i in payload["ideas"]
    )
    return f"""<!doctype html>
<html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>Solana Narrative Radar</title>
<style>
body{{font-family:Inter,system-ui,sans-serif;background:#0b1020;color:#eef2ff;margin:0;padding:32px}} a{{color:#8be9fd}} .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}} .card,article{{background:#151b34;border:1px solid #2e365f;border-radius:18px;padding:20px;box-shadow:0 10px 30px #0004}} h1{{font-size:44px;margin-bottom:6px}} h2{{display:flex;justify-content:space-between}} .bar{{height:10px;background:#252d50;border-radius:99px;overflow:hidden}} .bar i{{display:block;height:100%;background:linear-gradient(90deg,#14f195,#9945ff)}} span{{color:#14f195;text-transform:uppercase;font-size:12px}} .muted{{color:#aab1d6}} 
</style></head><body>
<h1>Solana Narrative Radar</h1><p class='muted'>Generated {html.escape(payload['generated_at'])}; window {payload['days']} days.</p>
<div class='grid'>{''.join(cards)}</div>
<h2>Build ideas</h2>{ideas}
</body></html>"""


def write_outputs(payload: dict[str, Any], out_dir: str | Path) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "signals.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False))
    (out / "report.md").write_text(render_markdown(payload))
    (out / "dashboard.html").write_text(render_html(payload))


def make_payload(days: int, signals: dict[str, Any], narratives: list[dict[str, Any]], ideas: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "days": days,
        "signals": signals,
        "narratives": narratives,
        "ideas": ideas,
    }
