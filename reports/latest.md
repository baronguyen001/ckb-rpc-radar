# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-27T14:36:14+00:00 (UTC)
- Runs: 10
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 10 | 10 | 1 | 166.5 | 237.8 | 0 |
| mainnet-ckbapp-dev | mainnet | 7 | 7 | 0 | 246.8 | 349.6 | 0 |
| testnet-ckb-dev | testnet | 10 | 10 | 2 | 181.3 | 264.5 | 0 |
| testnet-ckbapp-dev | testnet | 7 | 7 | 0 | 193.4 | 465.4 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
