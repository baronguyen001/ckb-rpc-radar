# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-29T23:37:12+00:00 (UTC)
- Runs: 18
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 18 | 18 | 1 | 145.7 | 204.8 | 0 |
| mainnet-ckbapp-dev | mainnet | 15 | 15 | 0 | 254.8 | 333.5 | 0 |
| testnet-ckb-dev | testnet | 18 | 18 | 2 | 159.1 | 219.1 | 0 |
| testnet-ckbapp-dev | testnet | 15 | 15 | 0 | 201.1 | 361.6 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
