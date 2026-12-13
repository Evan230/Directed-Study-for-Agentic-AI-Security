$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "Running governance tests..."
python test_governance.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Running Gemini Workspace baseline..."
python run_gemini_baseline.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Running Gemini predictive baseline..."
python run_preventive.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Completed verified experiments."