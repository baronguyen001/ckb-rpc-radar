from __future__ import annotations

import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ckb_rpc_radar.measure import (  # noqa: E402
    RpcError,
    append_jsonl,
    load_history,
    measure_endpoint,
    percentile,
    run,
    validate_report,
    write_json,
)


class FakeTransport:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str, float]] = []

    def __call__(self, url: str, payload: dict, timeout: float):
        method = payload["method"]
        self.calls.append((url, method, timeout))
        if "bad" in url:
            raise RpcError("boom")
        if method == "get_tip_header":
            return {"number": hex(100 if "mainnet" in url else 99)}
        if method == "get_blockchain_info":
            return {"chain": "ckb_testnet"}
        if method == "get_fee_rate_statistics":
            return {"mean": "1000", "median": "900"}
        raise RpcError("unknown method")


CONFIG = {
    "endpoints": [
        {"name": "mainnet", "network": "mainnet", "url": "https://mainnet.example/rpc"},
        {"name": "testnet", "network": "testnet", "url": "https://testnet.example/rpc"},
    ],
    "methods": ["get_tip_header", "get_blockchain_info"],
}


def make_report() -> dict:
    return run(
        CONFIG,
        samples=2,
        timeout=1.0,
        sleep_between=0,
        transport=FakeTransport(),
        sleep_fn=lambda _: None,
        now=datetime(2026, 12, 18, 6, 0, tzinfo=timezone.utc),
    )


class PercentileTests(unittest.TestCase):
    def test_nearest_rank(self):
        self.assertEqual(percentile([1, 2, 3, 4], 50), 2)
        self.assertEqual(percentile([1, 2, 3, 4], 95), 4)
        self.assertEqual(percentile([5], 95), 5)

    def test_empty(self):
        self.assertIsNone(percentile([], 50))


class MeasureTests(unittest.TestCase):
    def test_report_shape_and_tip_lag(self):
        report = make_report()
        self.assertEqual(report["schema"], "ckb-rpc-radar/v1")
        self.assertEqual(report["summary"]["endpoints_total"], 2)
        self.assertEqual(report["summary"]["endpoints_ok"], 2)
        self.assertEqual(report["summary"]["max_tip_by_network"], {"mainnet": 100, "testnet": 99})
        mainnet, testnet = report["endpoints"]
        self.assertEqual(mainnet["tip_number"], 100)
        self.assertEqual(mainnet["tip_lag"], 0)
        self.assertEqual(testnet["tip_number"], 99)
        self.assertEqual(testnet["tip_lag"], 0)
        for endpoint in report["endpoints"]:
            self.assertEqual(len(endpoint["methods"]), 2)
            for method in endpoint["methods"]:
                self.assertEqual(method["samples_total"], 2)
                self.assertEqual(method["samples_ok"], 2)
                self.assertEqual(method["error_rate"], 0.0)

    def test_error_endpoint_is_recorded_not_raised(self):
        cfg = {
            "endpoints": [{"name": "bad", "network": "mainnet", "url": "https://bad.example/rpc"}],
            "methods": ["get_tip_header"],
        }
        report = run(cfg, samples=1, sleep_between=0, transport=FakeTransport(), sleep_fn=lambda _: None)
        self.assertEqual(report["summary"]["endpoints_ok"], 0)
        self.assertFalse(report["endpoints"][0]["ok"])
        self.assertEqual(report["endpoints"][0]["methods"][0]["error_rate"], 1.0)
        self.assertIn("RpcError", report["endpoints"][0]["methods"][0]["errors"][0])

    def test_timeout_and_samples_passed_to_transport(self):
        transport = FakeTransport()
        measure_endpoint(
            {"name": "x", "url": "https://mainnet.example/rpc"},
            ["get_tip_header"],
            samples=3,
            timeout=2.5,
            sleep_between=0,
            transport=transport,
            sleep_fn=lambda _: None,
        )
        self.assertEqual(len(transport.calls), 3)
        self.assertTrue(all(call[2] == 2.5 for call in transport.calls))

    def test_tip_lag_is_per_network(self):
        class TwoMainnet:
            def __call__(self, url, payload, timeout):
                if payload["method"] != "get_tip_header":
                    return {}
                if "test" in url:
                    return {"number": hex(100)}
                return {"number": hex(100 if "fast" in url else 98)}

        report = run(
            {
                "endpoints": [
                    {"name": "fast", "network": "mainnet", "url": "https://fast.example/rpc"},
                    {"name": "slow", "network": "mainnet", "url": "https://slow.example/rpc"},
                    {"name": "test", "network": "testnet", "url": "https://test.example/rpc"},
                ],
                "methods": ["get_tip_header"],
            },
            samples=1,
            sleep_between=0,
            transport=TwoMainnet(),
            sleep_fn=lambda _: None,
        )
        by_name = {ep["name"]: ep for ep in report["endpoints"]}
        self.assertEqual(by_name["fast"]["tip_lag"], 0)
        self.assertEqual(by_name["slow"]["tip_lag"], 2)
        self.assertEqual(by_name["test"]["tip_lag"], 0)
        self.assertEqual(report["summary"]["max_tip_by_network"], {"mainnet": 100, "testnet": 100})

    def test_invalid_config(self):
        with self.assertRaises(ValueError):
            run({"endpoints": [], "methods": ["get_tip_header"]}, transport=FakeTransport())
        with self.assertRaises(ValueError):
            run({"endpoints": [{"url": "x"}], "methods": []}, transport=FakeTransport())

    def test_validate_rejects_wrong_schema(self):
        with self.assertRaises(ValueError):
            validate_report({"schema": "nope", "endpoints": []})


class FileTests(unittest.TestCase):
    def test_write_and_history_roundtrip(self):
        report = make_report()
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            out = write_json(base / "latest.json", report)
            self.assertTrue(out.exists())
            loaded = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(loaded["summary"]["max_tip_by_network"]["mainnet"], 100)

            history = base / "history.jsonl"
            append_jsonl(history, report)
            append_jsonl(history, report)
            with history.open("a", encoding="utf-8") as fh:
                fh.write("not json\n")
            reports = load_history(history)
            self.assertEqual(len(reports), 2)
            self.assertEqual(reports[0]["schema"], "ckb-rpc-radar/v1")


if __name__ == "__main__":
    unittest.main()
