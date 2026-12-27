# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-27T19:46:08+00:00 (UTC)
- Runs: 11
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 11 | 11 | 1 | 162.0 | 230.2 | 0 |
| mainnet-ckbapp-dev | mainnet | 8 | 8 | 0 | 247.8 | 338.6 | 0 |
| testnet-ckb-dev | testnet | 11 | 11 | 2 | 180.3 | 259.6 | 0 |
| testnet-ckbapp-dev | testnet | 8 | 8 | 0 | 197.6 | 446.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
