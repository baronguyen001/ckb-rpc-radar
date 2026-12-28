# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-28T17:47:27+00:00 (UTC)
- Runs: 14
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 14 | 14 | 1 | 151.7 | 215.1 | 0 |
| mainnet-ckbapp-dev | mainnet | 11 | 11 | 0 | 252.9 | 343.0 | 0 |
| testnet-ckb-dev | testnet | 14 | 14 | 2 | 166.7 | 235.0 | 0 |
| testnet-ckbapp-dev | testnet | 11 | 11 | 0 | 201.6 | 403.6 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
