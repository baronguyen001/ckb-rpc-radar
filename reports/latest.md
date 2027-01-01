# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2027-01-01T23:36:30+00:00 (UTC)
- Runs: 28
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 28 | 28 | 1 | 136.5 | 199.2 | 0 |
| mainnet-ckbapp-dev | mainnet | 25 | 25 | 0 | 266.2 | 334.0 | 0 |
| testnet-ckb-dev | testnet | 28 | 28 | 3 | 149.0 | 207.8 | 0 |
| testnet-ckbapp-dev | testnet | 25 | 25 | 0 | 210.9 | 329.0 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
