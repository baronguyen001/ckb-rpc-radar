# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-27T00:46:55+00:00 (UTC)
- Runs: 8
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 8 | 8 | 1 | 194.7 | 280.9 | 0 |
| mainnet-ckbapp-dev | mainnet | 5 | 5 | 0 | 239.8 | 354.2 | 0 |
| testnet-ckb-dev | testnet | 8 | 8 | 2 | 213.8 | 309.5 | 0 |
| testnet-ckbapp-dev | testnet | 5 | 5 | 0 | 193.6 | 556.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
