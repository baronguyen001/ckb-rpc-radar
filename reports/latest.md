# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2026-12-30T23:53:41+00:00 (UTC)
- Runs: 21
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 21 | 21 | 1 | 146.7 | 208.4 | 0 |
| mainnet-ckbapp-dev | mainnet | 18 | 18 | 0 | 268.9 | 338.9 | 0 |
| testnet-ckb-dev | testnet | 21 | 21 | 3 | 161.4 | 218.7 | 0 |
| testnet-ckbapp-dev | testnet | 18 | 18 | 0 | 211.5 | 358.3 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
