from __future__ import annotations

import tempfile
from pathlib import Path

from .cli import run
from .ideas import generate_ideas
from .narratives import score_narratives
from .sample_data import sample_signals


def run_tests() -> None:
    signals = sample_signals()
    narratives = score_narratives(signals)
    assert narratives, "expected narratives"
    assert narratives[0]["score"] > 0, "expected positive score"
    ideas = generate_ideas(narratives)
    assert ideas and "mvp_scope" in ideas[0], "expected generated ideas"
    with tempfile.TemporaryDirectory() as td:
        payload = run(days=14, out=td, offline=True, data_dir="data")
        assert payload["narratives"], "expected payload narratives"
        for name in ["signals.json", "report.md", "dashboard.html"]:
            assert (Path(td) / name).exists(), f"missing {name}"
