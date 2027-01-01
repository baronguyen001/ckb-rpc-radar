# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2027-01-01T08:17:42+00:00 (UTC)
- Runs: 26
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 26 | 26 | 1 | 137.9 | 202.4 | 0 |
| mainnet-ckbapp-dev | mainnet | 23 | 23 | 0 | 271.0 | 339.6 | 0 |
| testnet-ckb-dev | testnet | 26 | 26 | 3 | 151.4 | 211.4 | 0 |
| testnet-ckbapp-dev | testnet | 23 | 23 | 0 | 210.8 | 333.9 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
