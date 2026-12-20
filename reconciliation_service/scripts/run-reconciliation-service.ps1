param(
    [int]$Port = 8002,
    [ValidateSet("local", "production")]
    [string]$Profile = "local"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$Python = Join-Path $RepoRoot "reconciliation_service\.venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    $Python = "python"
}

. (Join-Path $RepoRoot "scripts\load-env.ps1")
$env:RECON_PROFILE = $Profile
Write-Host "Starting reconciliation_service on http://127.0.0.1:$Port (profile=$Profile)..."
Push-Location $RepoRoot
try {
    & $Python -m uvicorn reconciliation_service.app.main:app --host 127.0.0.1 --port $Port
} finally {
    Pop-Location
}
