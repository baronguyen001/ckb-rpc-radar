# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-29T17:59:38+00:00 (UTC)
- Runs: 17
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 17 | 17 | 1 | 147.7 | 205.9 | 0 |
| mainnet-ckbapp-dev | mainnet | 14 | 14 | 0 | 259.7 | 342.7 | 0 |
| testnet-ckb-dev | testnet | 17 | 17 | 2 | 162.9 | 225.5 | 0 |
| testnet-ckbapp-dev | testnet | 14 | 14 | 0 | 206.4 | 376.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
