from __future__ import annotations

import argparse
import sys

from .collectors import collect_all
from .ideas import generate_ideas
from .narratives import score_narratives
from .render import make_payload, write_outputs


def run(days: int, out: str, offline: bool, data_dir: str) -> dict:
    signals = collect_all(days=days, offline=offline, data_dir=data_dir)
    narratives = score_narratives(signals, days=days)
    ideas = generate_ideas(narratives)
    payload = make_payload(days, signals, narratives, ideas)
    write_outputs(payload, out)
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="solana-narrative-radar")
    sub = parser.add_subparsers(dest="cmd")

    run_p = sub.add_parser("run", help="collect signals and generate report/dashboard")
    run_p.add_argument("--days", type=int, default=14)
    run_p.add_argument("--out", default="outputs")
    run_p.add_argument("--offline", action="store_true")
    run_p.add_argument("--data-dir", default="data")

    sub.add_parser("test", help="run built-in smoke tests")

    args = parser.parse_args(argv)
    if args.cmd == "run":
        payload = run(args.days, args.out, args.offline, args.data_dir)
        print(f"wrote {args.out}/report.md, dashboard.html, signals.json")
        print("top narratives:", ", ".join(f"{n['cluster']}={n['score']}" for n in payload["narratives"][:5]))
        return 0
    if args.cmd == "test":
        from .tests import run_tests
        run_tests()
        print("ok")
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
