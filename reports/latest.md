# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-29T09:33:37+00:00 (UTC)
- Runs: 16
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 16 | 16 | 1 | 149.7 | 209.7 | 0 |
| mainnet-ckbapp-dev | mainnet | 13 | 13 | 0 | 260.2 | 346.7 | 0 |
| testnet-ckb-dev | testnet | 16 | 16 | 2 | 163.0 | 226.4 | 0 |
| testnet-ckbapp-dev | testnet | 13 | 13 | 0 | 206.7 | 388.4 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
