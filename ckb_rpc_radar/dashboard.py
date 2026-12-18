from __future__ import annotations

import html
from pathlib import Path
from typing import Any

_CSS = """
:root{color-scheme:light dark;--bg:#0b0f14;--card:#121821;--line:#243040;--text:#e6edf3;--muted:#8b98a8;--ok:#3fb950;--warn:#d29922;--bad:#f85149;--accent:#58a6ff}
*{box-sizing:border-box}body{margin:0;padding:24px;background:var(--bg);color:var(--text);font:14px/1.5 ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
h1{font-size:22px;margin:0 0 4px}h2{font-size:16px;margin:28px 0 10px}.sub{color:var(--muted);margin:0 0 20px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.card .k{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.04em}
.card .v{font-size:22px;font-weight:600;margin-top:4px}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}
th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}
th{color:var(--muted);font-weight:500;font-size:12px;text-transform:uppercase;letter-spacing:.03em}
tr:last-child td{border-bottom:0}
.ok{color:var(--ok)}.warn{color:var(--warn)}.bad{color:var(--bad)}.muted{color:var(--muted)}
.wrap{overflow-x:auto;border-radius:10px}
footer{margin-top:28px;color:var(--muted);font-size:12px}
code{background:#1c2531;padding:1px 5px;border-radius:4px}
"""


def _fmt(value: Any, suffix: str = "") -> str:
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:.1f}{suffix}"
    return f"{value}{suffix}"


def _status(ok: bool) -> str:
    return '<span class="ok">OK</span>' if ok else '<span class="bad">FAIL</span>'


def _lag_class(lag: Any) -> str:
    if lag is None:
        return "muted"
    if lag == 0:
        return "ok"
    if lag <= 2:
        return "warn"
    return "bad"


def _method(endpoint: dict[str, Any], name: str) -> dict[str, Any] | None:
    for item in endpoint.get("methods", []):
        if item.get("method") == name:
            return item
    return None


def render_html(reports: list[dict[str, Any]], title: str = "CKB RPC Radar") -> str:
    if not reports:
        return (
            "<!doctype html><meta charset='utf-8'><title>CKB RPC Radar</title>"
            "<body style='font-family:system-ui;padding:24px'>No data yet.</body>"
        )

    latest = reports[-1]
    endpoints = latest.get("endpoints", [])
    healthy = sum(1 for ep in endpoints if ep.get("ok"))
    lags = [ep.get("tip_lag") for ep in endpoints if ep.get("tip_lag") is not None]
    max_lag = max(lags) if lags else None
    method_names: list[str] = []
    for ep in endpoints:
        for item in ep.get("methods", []):
            name = item.get("method")
            if name and name not in method_names:
                method_names.append(name)

    cards = [
        ("Endpoints", f"{healthy}/{len(endpoints)}"),
        ("Max tip lag", _fmt(max_lag, " blocks")),
        ("Last run (UTC)", html.escape(str(latest.get("run_at", "")))),
        ("Samples / method", _fmt(latest.get("settings", {}).get("samples"))),
    ]
    card_html = "".join(
        f'<div class="card"><div class="k">{html.escape(k)}</div>'
        f'<div class="v">{v}</div></div>'
        for k, v in cards
    )

    head = "<tr><th>Endpoint</th><th>Network</th><th>Status</th><th>Tip</th><th>Tip lag</th>"
    for name in method_names:
        head += f"<th>{html.escape(name)} p50</th><th>p95</th><th>Err</th>"
    head += "</tr>"

    rows = []
    for ep in endpoints:
        lag = ep.get("tip_lag")
        cells = [
            f"<td>{html.escape(str(ep.get('name', '')))}</td>",
            f"<td>{html.escape(str(ep.get('network', '')))}</td>",
            f"<td>{_status(bool(ep.get('ok')))}</td>",
            f"<td>{_fmt(ep.get('tip_number'))}</td>",
            f'<td class="{_lag_class(lag)}">{_fmt(lag)}</td>',
        ]
        for name in method_names:
            item = _method(ep, name)
            if not item:
                cells += ["<td>—</td>", "<td>—</td>", "<td>—</td>"]
            else:
                err = f"{item.get('error_rate', 0) * 100:.0f}%"
                cells += [
                    f"<td>{_fmt(item.get('p50_ms'))}</td>",
                    f"<td>{_fmt(item.get('p95_ms'))}</td>",
                    f"<td>{err}</td>",
                ]
        rows.append("<tr>" + "".join(cells) + "</tr>")

    history_rows = []
    for report in reports[-12:][::-1]:
        for ep in report.get("endpoints", []):
            tip = _method(ep, "get_tip_header")
            history_rows.append(
                "<tr>"
                f"<td>{html.escape(str(report.get('run_at', '')))}</td>"
                f"<td>{html.escape(str(ep.get('name', '')))}</td>"
                f"<td>{_fmt(ep.get('tip_number'))}</td>"
                f'<td class="{_lag_class(ep.get("tip_lag"))}">{_fmt(ep.get("tip_lag"))}</td>'
                f"<td>{_fmt(tip.get('p50_ms') if tip else None)}</td>"
                f"<td>{_fmt(tip.get('p95_ms') if tip else None)}</td>"
                "</tr>"
            )

    latest_settings = latest.get("settings", {})
    samples = _fmt(latest_settings.get("samples"))
    timeout = _fmt(latest_settings.get("timeout_s"))

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<style>{_CSS}</style></head>
<body>
<h1>{html.escape(title)}</h1>
<p class="sub">Read-only latency / error / tip-lag measurements for public CKB RPC endpoints.
No wallet, no keys, no transactions. Times in milliseconds.</p>
<div class="cards">{card_html}</div>
<h2>Latest run</h2>
<div class="wrap"><table><thead>{head}</thead><tbody>{''.join(rows)}</tbody></table></div>
<h2>Recent history</h2>
<div class="wrap"><table><thead><tr><th>Run (UTC)</th><th>Endpoint</th><th>Tip</th><th>Tip lag</th><th>Tip p50</th><th>Tip p95</th></tr></thead>
<tbody>{''.join(history_rows)}</tbody></table></div>
<footer>Method: {samples} samples per method, {timeout} s timeout, sequential calls, GitHub-hosted runner location.
Numbers are indicative, not a universal ranking. Source: <code>ckb-rpc-radar</code>.</footer>
</body></html>
"""


def write_dashboard(path: str | Path, reports: list[dict[str, Any]], title: str = "CKB RPC Radar") -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_html(reports, title), encoding="utf-8")
    return target
