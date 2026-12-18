# Chạy CKB RPC Radar trên Windows (PowerShell).
# Không cần cài gói: chỉ Python 3.10+ và stdlib.
python -m unittest discover -s tests -t . 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Error "Tests failed"
    exit $LASTEXITCODE
}

python -m ckb_rpc_radar `
  --config config/endpoints.json `
  --out data/latest.json `
  --history data/history.jsonl `
  --dashboard site/index.html `
  --report reports/latest.md `
  --samples 2
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Output "Xong. Mo site/index.html de xem dashboard."
