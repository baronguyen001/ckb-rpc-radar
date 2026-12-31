# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-31T02:42:08+00:00 (UTC)
- Runs: 22
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 22 | 22 | 1 | 148.0 | 209.2 | 0 |
| mainnet-ckbapp-dev | mainnet | 19 | 19 | 0 | 272.5 | 340.5 | 0 |
| testnet-ckb-dev | testnet | 22 | 22 | 3 | 162.9 | 224.5 | 0 |
| testnet-ckbapp-dev | testnet | 19 | 19 | 0 | 215.8 | 355.8 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
