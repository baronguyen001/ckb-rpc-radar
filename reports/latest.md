# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-30T06:23:18+00:00 (UTC)
- Runs: 19
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 19 | 19 | 1 | 145.5 | 204.1 | 0 |
| mainnet-ckbapp-dev | mainnet | 16 | 16 | 0 | 265.1 | 340.4 | 0 |
| testnet-ckb-dev | testnet | 19 | 19 | 2 | 159.7 | 217.7 | 0 |
| testnet-ckbapp-dev | testnet | 16 | 16 | 0 | 206.6 | 360.6 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
