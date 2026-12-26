# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-26T09:52:14+00:00 (UTC)
- Runs: 5
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 5 | 5 | 1 | 257.7 | 382.3 | 0 |
| mainnet-ckbapp-dev | mainnet | 2 | 2 | 0 | 224.4 | 399.2 | 0 |
| testnet-ckb-dev | testnet | 5 | 5 | 0 | 259.2 | 394.7 | 0 |
| testnet-ckbapp-dev | testnet | 2 | 2 | 0 | 156.5 | 933.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
