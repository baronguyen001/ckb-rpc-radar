# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-30T15:08:11+00:00 (UTC)
- Runs: 20
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 20 | 20 | 1 | 149.0 | 210.1 | 0 |
| mainnet-ckbapp-dev | mainnet | 17 | 17 | 0 | 270.7 | 343.7 | 0 |
| testnet-ckb-dev | testnet | 20 | 20 | 3 | 161.5 | 218.8 | 0 |
| testnet-ckbapp-dev | testnet | 17 | 17 | 0 | 212.0 | 360.0 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
