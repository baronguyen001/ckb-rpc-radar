# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-29T01:53:26+00:00 (UTC)
- Runs: 15
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 15 | 15 | 1 | 152.8 | 214.8 | 0 |
| mainnet-ckbapp-dev | mainnet | 12 | 12 | 0 | 262.8 | 354.7 | 0 |
| testnet-ckb-dev | testnet | 15 | 15 | 2 | 163.4 | 229.6 | 0 |
| testnet-ckbapp-dev | testnet | 12 | 12 | 0 | 202.7 | 391.1 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
