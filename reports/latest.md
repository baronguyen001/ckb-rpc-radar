# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-27T23:52:12+00:00 (UTC)
- Runs: 12
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 12 | 12 | 1 | 153.9 | 218.7 | 0 |
| mainnet-ckbapp-dev | mainnet | 9 | 9 | 0 | 239.9 | 328.3 | 0 |
| testnet-ckb-dev | testnet | 12 | 12 | 2 | 170.3 | 244.9 | 0 |
| testnet-ckbapp-dev | testnet | 9 | 9 | 0 | 192.2 | 418.7 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
