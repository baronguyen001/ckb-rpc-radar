# CKB RPC Radar — weekly report

- Period: 2026-12-18T05:41:23+00:00 → 2027-01-02T06:09:59+00:00 (UTC)
- Runs: 29
- Source: `data/history.jsonl`; method: read-only JSON-RPC calls, see README.

## Endpoint summary

| Endpoint | Network | Runs | OK runs | Max tip lag | Avg p50 (ms) | Avg p95 (ms) | Avg error rate |
|---|---|---:|---:|---:|---:|---:|---:|
| mainnet-ckb-dev | mainnet | 29 | 29 | 1 | 135.2 | 196.4 | 0 |
| mainnet-ckbapp-dev | mainnet | 26 | 26 | 0 | 265.1 | 331.0 | 0 |
| testnet-ckb-dev | testnet | 29 | 29 | 3 | 149.2 | 207.3 | 0 |
| testnet-ckbapp-dev | testnet | 26 | 26 | 0 | 210.2 | 325.0 | 0 |

## Incidents

No failed JSON-RPC calls recorded in this period.

## Notes

- Latency depends on runner location; do not compare numbers across regions as if they were absolute.
- `tip_lag` is computed within the same network only.
- p95 with 3 samples equals the max; treat small samples as indicative, not statistical proof.
- No wallet, no keys, no transactions were used.
