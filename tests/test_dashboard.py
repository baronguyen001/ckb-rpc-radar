from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ckb_rpc_radar.dashboard import render_html, write_dashboard  # noqa: E402
from ckb_rpc_radar.measure import run  # noqa: E402


class Transport:
    def __call__(self, url: str, payload: dict, timeout: float):
        method = payload["method"]
        if method == "get_tip_header":
            return {"number": hex(200 if "mainnet" in url else 199)}
        if method == "get_blockchain_info":
            return {"chain": "ckb"}
        return {"mean": "1", "median": "1"}


def report() -> dict:
    return run(
        {
            "endpoints": [
                {"name": "mainnet-x", "network": "mainnet", "url": "https://mainnet.example/rpc"},
                {"name": "testnet-x", "network": "testnet", "url": "https://testnet.example/rpc"},
            ],
            "methods": ["get_tip_header", "get_blockchain_info"],
        },
        samples=1,
        sleep_between=0,
        transport=Transport(),
        sleep_fn=lambda _: None,
        now=datetime(2026, 12, 18, 6, 0, tzinfo=timezone.utc),
    )


class DashboardTests(unittest.TestCase):
    def test_render_contains_endpoint_and_status(self):
        html = render_html([report()])
        self.assertIn("mainnet-x", html)
        self.assertIn("testnet-x", html)
        self.assertIn("OK", html)
        self.assertIn("Tip lag", html)
        self.assertIn("get_tip_header p50", html)
        self.assertIn("2026-12-18T06:00:00+00:00", html)

    def test_empty_state(self):
        html = render_html([])
        self.assertIn("No data yet", html)

    def test_write_dashboard(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "site" / "index.html"
            out = write_dashboard(target, [report()])
            self.assertTrue(out.exists())
            self.assertIn("<table>", out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
