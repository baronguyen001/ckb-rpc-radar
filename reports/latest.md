# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-26T16:24:10+00:00 (UTC)
- Runs: 6
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 6 | 6 | 1 | 220.9 | 330.3 | 0 |
| mainnet-ckbapp-dev | mainnet | 3 | 3 | 0 | 228.5 | 379.7 | 0 |
| testnet-ckb-dev | testnet | 6 | 6 | 1 | 222.3 | 336.6 | 0 |
| testnet-ckbapp-dev | testnet | 3 | 3 | 0 | 148.5 | 672.2 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
