# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-28T06:29:11+00:00 (UTC)
- Runs: 13
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 13 | 13 | 1 | 153.0 | 214.3 | 0 |
| mainnet-ckbapp-dev | mainnet | 10 | 10 | 0 | 241.2 | 337.0 | 0 |
| testnet-ckb-dev | testnet | 13 | 13 | 2 | 166.6 | 238.0 | 0 |
| testnet-ckbapp-dev | testnet | 10 | 10 | 0 | 198.9 | 406.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
