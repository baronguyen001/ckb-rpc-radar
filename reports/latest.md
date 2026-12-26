# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-26T20:53:21+00:00 (UTC)
- Runs: 7
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 7 | 7 | 1 | 205.9 | 303.0 | 0 |
| mainnet-ckbapp-dev | mainnet | 4 | 4 | 0 | 237.6 | 373.3 | 0 |
| testnet-ckb-dev | testnet | 7 | 7 | 2 | 214.7 | 321.2 | 0 |
| testnet-ckbapp-dev | testnet | 4 | 4 | 0 | 178.8 | 601.4 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
