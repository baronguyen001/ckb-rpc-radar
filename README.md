# ckb-rpc-radar

Read-only measurement of public CKB RPC endpoints: latency, errors, and tip lag.

No wallet, no private keys, no signing, no transactions. Every RPC method used here is a read.

This is a small, reproducible tool intended for CKB developers who need to know whether a slow
dApp is their code or their RPC endpoint. It is not a load test and not an SLA monitor.

## Quick start

Requires Python 3.10+ (standard library only).

```bash
python -m ckb_rpc_radar \
  --config config/endpoints.json \
  --out data/latest.json \
  --history data/history.jsonl \
  --dashboard site/index.html \
  --report reports/latest.md
```

Run tests:

```bash
python -m unittest discover -s tests -t . -v
```

Quick check without keeping a full run: use `--samples 1` and a temporary `--out` path (the CLI still
writes the JSON so you can inspect it).

## What is measured

For each endpoint and each read-only method:

- `get_tip_header`
- `get_blockchain_info`
- `get_fee_rate_statistics`

The tool records, per method:

| Field | Meaning |
|---|---|
| `samples_total` | calls attempted |
| `samples_ok` | calls that returned a JSON-RPC result |
| `error_rate` | failed / attempted |
| `p50_ms`, `p95_ms` | nearest-rank latency percentiles (milliseconds) |
| `min_ms`, `max_ms` | fastest / slowest successful call |
| `errors` | first three error strings |

Across endpoints:

- `tip_number` — tip height from `get_tip_header`
- `tip_lag` — `max(tip_number)` **within the same network** minus this endpoint's tip (blocks)

A lag of 0 means the fastest endpoint on that network in this run; it does not mean the endpoint is
globally correct. All results are from one runner location at one moment.

## Output

`data/latest.json` follows `ckb-rpc-radar/v1`:

```json
{
  "schema": "ckb-rpc-radar/v1",
  "run_at": "2026-12-18T06:00:00+00:00",
  "runner": {"platform": "Linux", "release": "...", "python": "3.12.x"},
  "settings": {"samples": 3, "timeout_s": 5.0, "methods": ["get_tip_header"]},
  "summary": {"endpoints_total": 2, "endpoints_ok": 2, "endpoints_failed": 0,
              "max_tip_by_network": {"mainnet": 123, "testnet": 99}},
  "endpoints": [
    {
      "name": "mainnet-ckb-dev",
      "url": "https://mainnet.ckb.dev/rpc",
      "network": "mainnet",
      "ok": true,
      "tip_number": 123,
      "tip_lag": 0,
      "methods": [
        {"method": "get_tip_header", "samples_total": 3, "samples_ok": 3,
         "error_rate": 0.0, "p50_ms": 210.5, "p95_ms": 240.1, "min_ms": 200.0, "max_ms": 240.1}
      ]
    }
  ]
}
```

`data/history.jsonl` appends one compact report per line, so the dashboard can show a trend
without a database.

## Dashboard

`--dashboard site/index.html` renders a static page from `data/history.jsonl` (or the current run
if history is empty). It has no JavaScript, no external fonts, and no network calls.

`--report reports/latest.md` renders a Markdown summary (endpoint table + incidents) from the same
history. It is a draft for a weekly report, not a substitute for human review.

## Schedule

`.github/workflows/radar.yml` measures once an hour from a GitHub runner and commits the result. GitHub may start
a scheduled run late or skip it. Runs before the workflow was added were started by hand from Vietnam, so their
latency cannot be compared with later ones.

## Add an endpoint

Append to `config/endpoints.json`:

```json
{"name": "my-node", "network": "mainnet", "url": "https://my-node.example/rpc"}
```

Rules:

- Read-only, public, no API key in the URL or config.
- Respect the operator's rate limits. The default is 3 samples per method, 200 ms apart.
- The four listed endpoints answer HTTP 403 to the default `Python-urllib` user agent (checked 26 December
  2026). This tool sends its own user agent.
- If the endpoint returns 429, do not lower the interval; add it to your own fork or wait.

## Methodology and limitations

- Sequential calls, 3 samples per method, 5 s timeout, 200 ms between samples.
- Percentiles use nearest-rank, not interpolation; with 3 samples, p95 equals the max.
- Latency includes TLS, DNS, network and server time. Runner location matters.
- A failed JSON-RPC call counts as an error; HTTP errors are recorded as `RPCError: HTTP NNN`.
- v1 only uses methods with no parameters. `get_block_by_number`, `get_transaction` and `get_cells`
  need stable fixtures/params and are on the roadmap.
- No retries/backoff yet: the goal is to observe errors, not hide them.
- No claim of "best endpoint". Publish sample size and runner location with any comparison.

## Security

- Read-only RPC calls over HTTPS.
- No secrets, keys, mnemonics, cookies, or authenticated endpoints.
- Do not add a config with credentials. Do not commit `.env`.
- The tool never signs or sends a transaction.

## Related

[ckb-witness](https://github.com/pennyops/ckb-witness) cross-checks CKB RPC sources for lag and disagreement,
including block hashes and the indexer. Use it if you need to know whether an endpoint is correct. This repo
only records latency, errors and tip lag over time.

## Roadmap (v2)

- Add `get_block_by_number` (recent tip) and `get_transaction` (known fixture) with params.
- Multi-region runners (GitHub matrix) to separate endpoint latency from runner location.
- Weekly Markdown report generated from `history.jsonl`.
- Optional Prometheus textfile export.
- Endpoint status page with 24 h / 7 d error rates.

## License

MIT. See `LICENSE`.
