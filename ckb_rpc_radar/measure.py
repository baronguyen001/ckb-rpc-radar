from __future__ import annotations

import json
import math
import platform
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

SCHEMA = "ckb-rpc-radar/v1"
USER_AGENT = "ckb-rpc-radar/0.1 (+https://github.com/baronguyen001/ckb-rpc-radar)"


class RpcError(RuntimeError):
    """JSON-RPC trả lỗi hoặc HTTP lỗi."""

    def __init__(self, message: str, code: int | None = None, data: Any = None) -> None:
        super().__init__(message)
        self.code = code
        self.data = data


def default_transport(url: str, payload: dict[str, Any], timeout: float) -> Any:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        raise RpcError(f"HTTP {exc.code}") from exc
    except urllib.error.URLError as exc:
        raise RpcError(f"URL error: {exc.reason}") from exc
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RpcError(f"invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise RpcError("JSON-RPC response is not an object")
    if data.get("error"):
        err = data["error"]
        if isinstance(err, dict):
            raise RpcError(str(err.get("message", err)), err.get("code"), err.get("data"))
        raise RpcError(str(err))
    if "result" not in data:
        raise RpcError("JSON-RPC response has no result")
    return data["result"]


def percentile(values: list[float], p: float) -> float | None:
    """Nearest-rank percentile; p in (0, 100]."""
    if not values:
        return None
    ordered = sorted(values)
    k = max(0, math.ceil(p / 100.0 * len(ordered)) - 1)
    return ordered[k]


def _stats(latencies: list[float], total: int) -> dict[str, Any]:
    return {
        "samples_total": total,
        "samples_ok": len(latencies),
        "error_rate": round((total - len(latencies)) / total, 3) if total else 1.0,
        "p50_ms": round(percentile(latencies, 50), 1) if latencies else None,
        "p95_ms": round(percentile(latencies, 95), 1) if latencies else None,
        "min_ms": round(min(latencies), 1) if latencies else None,
        "max_ms": round(max(latencies), 1) if latencies else None,
    }


def measure_endpoint(
    endpoint: dict[str, Any],
    methods: list[str],
    samples: int = 3,
    timeout: float = 5.0,
    sleep_between: float = 0.2,
    transport: Callable[[str, dict[str, Any], float], Any] = default_transport,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> dict[str, Any]:
    if samples < 1:
        raise ValueError("samples must be >= 1")
    url = endpoint["url"]
    method_results: list[dict[str, Any]] = []
    tip_number: int | None = None

    for method in methods:
        latencies: list[float] = []
        errors: list[str] = []
        for i in range(samples):
            payload = {"jsonrpc": "2.0", "id": i + 1, "method": method, "params": []}
            started = time.perf_counter()
            try:
                result = transport(url, payload, timeout)
                latencies.append((time.perf_counter() - started) * 1000.0)
                if method == "get_tip_header" and tip_number is None:
                    number = (result or {}).get("number")
                    if number is not None:
                        tip_number = int(str(number), 16)
            except Exception as exc:  # ghi lỗi, không dừng cả endpoint
                errors.append(f"{type(exc).__name__}: {exc}")
            if i < samples - 1 and sleep_between:
                sleep_fn(sleep_between)

        item = {"method": method, **_stats(latencies, samples)}
        if errors:
            item["errors"] = errors[:3]
        method_results.append(item)

    ok_any = any(m["samples_ok"] > 0 for m in method_results)
    return {
        "name": endpoint.get("name") or url,
        "url": url,
        "network": endpoint.get("network", "unknown"),
        "ok": ok_any,
        "tip_number": tip_number,
        "methods": method_results,
    }


def run(
    config: dict[str, Any],
    samples: int = 3,
    timeout: float = 5.0,
    sleep_between: float = 0.2,
    transport: Callable[[str, dict[str, Any], float], Any] = default_transport,
    sleep_fn: Callable[[float], None] = time.sleep,
    now: datetime | None = None,
) -> dict[str, Any]:
    endpoints = config.get("endpoints")
    methods = config.get("methods")
    if not isinstance(endpoints, list) or not endpoints:
        raise ValueError("config.endpoints must be a non-empty list")
    if not isinstance(methods, list) or not methods:
        raise ValueError("config.methods must be a non-empty list")

    measured = [
        measure_endpoint(
            ep,
            methods,
            samples=samples,
            timeout=timeout,
            sleep_between=sleep_between,
            transport=transport,
            sleep_fn=sleep_fn,
        )
        for ep in endpoints
    ]
    tips_by_network: dict[str, int] = {}
    for item in measured:
        tip = item.get("tip_number")
        network = str(item.get("network", "unknown"))
        if tip is not None:
            tips_by_network[network] = max(tips_by_network.get(network, tip), tip)

    for item in measured:
        tip = item.get("tip_number")
        max_tip = tips_by_network.get(str(item.get("network", "unknown")))
        item["tip_lag"] = (max_tip - tip) if (max_tip is not None and tip is not None) else None

    healthy = sum(1 for e in measured if e["ok"])
    report = {
        "schema": SCHEMA,
        "run_at": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds"),
        "runner": {
            "platform": platform.system(),
            "release": platform.release(),
            "python": platform.python_version(),
        },
        "settings": {
            "samples": samples,
            "timeout_s": timeout,
            "methods": methods,
        },
        "summary": {
            "endpoints_total": len(measured),
            "endpoints_ok": healthy,
            "endpoints_failed": len(measured) - healthy,
            "max_tip_by_network": tips_by_network,
        },
        "endpoints": measured,
    }
    validate_report(report)
    return report


def validate_report(report: dict[str, Any]) -> None:
    if report.get("schema") != SCHEMA:
        raise ValueError("wrong schema")
    if not isinstance(report.get("run_at"), str):
        raise ValueError("run_at missing")
    endpoints = report.get("endpoints")
    if not isinstance(endpoints, list) or not endpoints:
        raise ValueError("endpoints missing")
    for ep in endpoints:
        for key in ("name", "url", "network", "ok", "methods"):
            if key not in ep:
                raise ValueError(f"endpoint missing {key}")
        if not isinstance(ep["methods"], list) or not ep["methods"]:
            raise ValueError("endpoint methods missing")
        for method in ep["methods"]:
            for key in ("method", "samples_total", "samples_ok", "error_rate"):
                if key not in method:
                    raise ValueError(f"method missing {key}")


def write_json(path: str | Path, report: dict[str, Any]) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return target


def append_jsonl(path: str | Path, report: dict[str, Any]) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(report, ensure_ascii=False, separators=(",", ":")) + "\n")
    return target


def load_history(path: str | Path) -> list[dict[str, Any]]:
    target = Path(path)
    if not target.exists():
        return []
    reports: list[dict[str, Any]] = []
    for line in target.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(item, dict) and item.get("schema") == SCHEMA:
            reports.append(item)
    return reports
