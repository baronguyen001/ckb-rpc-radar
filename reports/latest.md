# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2027-01-01T00:34:04+00:00 (UTC)
- Runs: 25
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 25 | 25 | 1 | 141.5 | 199.6 | 0 |
| mainnet-ckbapp-dev | mainnet | 22 | 22 | 0 | 272.7 | 341.6 | 0 |
| testnet-ckb-dev | testnet | 25 | 25 | 3 | 156.0 | 215.4 | 0 |
| testnet-ckbapp-dev | testnet | 22 | 22 | 0 | 214.1 | 341.0 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
