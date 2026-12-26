# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-26T09:21:48+00:00 (UTC)
- Runs: 4
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 4 | 4 | 1 | 304.6 | 443.3 | 0 |
| mainnet-ckbapp-dev | mainnet | 1 | 1 | 0 | 271.3 | 601.6 | 0 |
| testnet-ckb-dev | testnet | 4 | 4 | 0 | 303.6 | 464.5 | 0 |
| testnet-ckbapp-dev | testnet | 1 | 1 | 0 | 174.2 | 1627.9 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
