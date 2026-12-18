from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ckb_rpc_radar.report import render_markdown, write_markdown  # noqa: E402


def sample(run_at: str, error_rate: float = 0.0) -> dict:
    return {
        "schema": "ckb-rpc-radar/v1",
        "run_at": run_at,
        "endpoints": [
            {
                "name": "mainnet-x",
                "network": "mainnet",
                "ok": True,
                "tip_number": 100,
                "tip_lag": 0,
                "methods": [
                    {
                        "method": "get_tip_header",
                        "samples_total": 3,
                        "samples_ok": 3,
                        "error_rate": error_rate,
                        "p50_ms": 200.0,
                        "p95_ms": 300.0,
                    }
                ],
            }
        ],
    }


class ReportTests(unittest.TestCase):
    def test_render_summary(self):
        text = render_markdown([sample("2026-12-18T06:00:00+00:00"), sample("2026-12-18T07:00:00+00:00")])
        self.assertIn("# CKB RPC Radar — weekly report", text)
        self.assertIn("mainnet-x", text)
        self.assertIn("Runs: 2", text)
        self.assertIn("No failed JSON-RPC calls", text)

    def test_incident_listed(self):
        text = render_markdown([sample("2026-12-18T06:00:00+00:00", error_rate=0.5)])
        self.assertIn("error_rate=0.5", text)

    def test_empty(self):
        self.assertIn("No data", render_markdown([]))

    def test_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "reports" / "week.md"
            out = write_markdown(target, [sample("2026-12-18T06:00:00+00:00")])
            self.assertTrue(out.exists())
            self.assertIn("Endpoint summary", out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
