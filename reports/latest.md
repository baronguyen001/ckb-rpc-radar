# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2027-01-01T17:23:47+00:00 (UTC)
- Runs: 27
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 27 | 27 | 1 | 137.1 | 200.5 | 0 |
| mainnet-ckbapp-dev | mainnet | 24 | 24 | 0 | 269.9 | 337.1 | 0 |
| testnet-ckb-dev | testnet | 27 | 27 | 3 | 151.3 | 211.4 | 0 |
| testnet-ckbapp-dev | testnet | 24 | 24 | 0 | 213.2 | 335.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
