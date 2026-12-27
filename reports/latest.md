# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-27T07:13:44+00:00 (UTC)
- Runs: 9
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 9 | 9 | 1 | 177.7 | 254.7 | 0 |
| mainnet-ckbapp-dev | mainnet | 6 | 6 | 0 | 238.2 | 338.7 | 0 |
| testnet-ckb-dev | testnet | 9 | 9 | 2 | 193.7 | 284.6 | 0 |
| testnet-ckbapp-dev | testnet | 6 | 6 | 0 | 187.4 | 492.0 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
