from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .dashboard import write_dashboard
from .measure import append_jsonl, load_history, run, write_json
from .report import write_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ckb-rpc-radar",
        description="Measure read-only latency, errors and tip lag of public CKB RPC endpoints.",
    )
    parser.add_argument("--config", default="config/endpoints.json", help="JSON config path")
    parser.add_argument("--out", default="data/latest.json", help="latest report JSON path")
    parser.add_argument("--history", default="", help="append report to this JSONL file")
    parser.add_argument("--dashboard", default="", help="write static HTML dashboard here")
    parser.add_argument("--report", default="", help="write Markdown weekly report here")
    parser.add_argument("--title", default="CKB RPC Radar", help="dashboard title")
    parser.add_argument("--samples", type=int, default=3, help="samples per method (default 3)")
    parser.add_argument("--timeout", type=float, default=5.0, help="timeout seconds (default 5)")
    parser.add_argument("--sleep", type=float, default=0.2, help="sleep between samples (default 0.2)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
        report = run(
            config,
            samples=args.samples,
            timeout=args.timeout,
            sleep_between=args.sleep,
        )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    write_json(args.out, report)
    if args.history:
        append_jsonl(args.history, report)
    if args.dashboard:
        reports = load_history(args.history) if args.history else []
        if not reports:
            reports = [report]
        write_dashboard(args.dashboard, reports, title=args.title)
    if args.report:
        reports = load_history(args.history) if args.history else [report]
        if not reports:
            reports = [report]
        write_markdown(args.report, reports)

    summary = report["summary"]
    tips = summary.get("max_tip_by_network", {})
    tip_text = ", ".join(f"{network}={tip}" for network, tip in tips.items()) or "-"
    print(
        f"{report['run_at']} | endpoints {summary['endpoints_ok']}/{summary['endpoints_total']} ok"
        f" | max tip {tip_text}"
    )
    for ep in report["endpoints"]:
        tip = "-" if ep.get("tip_number") is None else ep["tip_number"]
        lag = "-" if ep.get("tip_lag") is None else ep["tip_lag"]
        parts = []
        for method in ep["methods"]:
            p50 = "-" if method.get("p50_ms") is None else f"{method['p50_ms']:.0f}ms"
            parts.append(f"{method['method']}={p50}/{method['error_rate'] * 100:.0f}%err")
        status = "ok" if ep.get("ok") else "FAIL"
        print(f"  {ep['name']:20} {status:4} tip={tip} lag={lag}  " + " ".join(parts))

    return 0 if summary["endpoints_ok"] else 2
