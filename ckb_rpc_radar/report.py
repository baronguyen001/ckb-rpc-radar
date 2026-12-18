from __future__ import annotations

from pathlib import Path
from statistics import mean
from typing import Any


def _avg(values: list[float]) -> float | None:
    return round(mean(values), 1) if values else None


def _fmt(value: Any, suffix: str = "") -> str:
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:.1f}{suffix}"
    return f"{value}{suffix}"


def render_markdown(reports: list[dict[str, Any]], title: str = "CKB RPC Radar — weekly report") -> str:
    if not reports:
        return f"# {title}\n\nNo data.\n"

    first = reports[0].get("run_at", "?")
    last = reports[-1].get("run_at", "?")
    lines = [
        f"# {title}",
        "",
        f"- Period: {first} → {last} (UTC)",
        f"- Runs: {len(reports)}",
        "- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.",
        "",
        "## Endpoint summary",
        "",
        "| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]

    # endpoint -> method -> lists
    stats: dict[str, dict[str, Any]] = {}
    incidents: list[str] = []
    for report in reports:
        for ep in report.get("endpoints", []):
            key = f'{ep.get("network", "?")}/{ep.get("name", "?")}'
            item = stats.setdefault(
                key,
                {"runs": 0, "ok": 0, "lags": [], "p50": [], "p95": [], "errors": []},
            )
            item["runs"] += 1
            if ep.get("ok"):
                item["ok"] += 1
            if ep.get("tip_lag") is not None:
                item["lags"].append(ep["tip_lag"])
            for method in ep.get("methods", []):
                if method.get("p50_ms") is not None:
                    item["p50"].append(method["p50_ms"])
                if method.get("p95_ms") is not None:
                    item["p95"].append(method["p95_ms"])
                item["errors"].append(method.get("error_rate", 0) or 0)
                if method.get("error_rate", 0):
                    incidents.append(
                        f'- {report.get("run_at", "?")} · {key} · `{method.get("method")}` '
                        f'error_rate={method.get("error_rate")}'
                    )

    for key, item in sorted(stats.items()):
        network, name = key.split("/", 1)
        max_lag = max(item["lags"]) if item["lags"] else None
        lines.append(
            f'| {name} | {network} | {item["runs"]} | {item["ok"]} | {_fmt(max_lag)} | '
            f'{_fmt(_avg(item["p50"]))} | {_fmt(_avg(item["p95"]))} | '
            f'{_fmt(round(mean(item["errors"]), 3) if item["errors"] else None)} |'
        )

    lines += ["", "## Incidents", ""]
    lines += incidents[:20] if incidents else ["No failed JSON-RPC calls recorded in this period."]

    lines += [
        "",
        "## Notes",
        "",
        "- Latency depends on runner location; do not compare numbers across regions as if they were absolute.",
        "- `tip_lag` is computed within the same network only.",
        "- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.",
        "- No wallet, no keys, no transactions were used.",
        "",
    ]
    return "\n".join(lines)


def write_markdown(path: str | Path, reports: list[dict[str, Any]], title: str = "CKB RPC Radar — weekly report") -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_markdown(reports, title), encoding="utf-8")
    return target
