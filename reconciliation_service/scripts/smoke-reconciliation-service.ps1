param(
    [string]$BaseUrl = "http://127.0.0.1:8002"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$DemoDir = Join-Path $RepoRoot "doc_service\data\demo"

$health = Invoke-RestMethod -Uri "$BaseUrl/health" -Method Get
if ($health.status -ne "ok") {
    throw "Health check failed"
}

$po = Get-Content (Join-Path $DemoDir "demo_purchase_order.result.json") -Raw | ConvertFrom-Json
$grn = Get-Content (Join-Path $DemoDir "demo_goods_received_note.result.json") -Raw | ConvertFrom-Json
$inv = Get-Content (Join-Path $DemoDir "demo_invoice.result.json") -Raw | ConvertFrom-Json

$body = @{
    dossier_id = "SMOKE-DEMO-01"
    purchase_order = $po
    goods_received_notes = @($grn)
    invoices = @($inv)
} | ConvertTo-Json -Depth 20

$report = Invoke-RestMethod -Uri "$BaseUrl/reconcile" -Method Post -ContentType "application/json" -Body $body
if (-not $report.human_validation_required) {
    throw "Expected human_validation_required=true"
}
if ($report.findings.Count -lt 3) {
    throw "Expected at least 3 findings on demo scenario"
}

Write-Host "OK - SMOKE-DEMO-01 status=$($report.functional_status) risk=$($report.risk_level) findings=$($report.findings.Count)"
