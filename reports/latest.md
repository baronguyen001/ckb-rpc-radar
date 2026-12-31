# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-31T10:52:51+00:00 (UTC)
- Runs: 23
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 23 | 23 | 1 | 142.8 | 202.4 | 0 |
| mainnet-ckbapp-dev | mainnet | 20 | 20 | 0 | 269.9 | 336.0 | 0 |
| testnet-ckb-dev | testnet | 23 | 23 | 3 | 156.9 | 216.2 | 0 |
| testnet-ckbapp-dev | testnet | 20 | 20 | 0 | 211.5 | 346.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
