param(
    [ValidateSet("info", "export-pdfs", "run")]
    [string]$Action = "info",
    [ValidateSet("train", "dev", "test")]
    [string]$Split = "dev",
    [ValidateRange(0, 100000)]
    [int]$Limit = 20,
    [string]$FaturaRoot = "",
    [string]$Templates = "",
    [string]$Report = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path

if ([string]::IsNullOrWhiteSpace($FaturaRoot)) {
    if (-not [string]::IsNullOrWhiteSpace($env:DOC_SERVICE_FATURA_ROOT)) {
        $FaturaRoot = $env:DOC_SERVICE_FATURA_ROOT
    } else {
        $FaturaRoot = Join-Path (Split-Path $RepoRoot -Parent) "FATURA\invoices_dataset_final"
    }
}

if (-not (Test-Path $FaturaRoot)) {
    Write-Error "FATURA dataset not found at '$FaturaRoot'. Pass -FaturaRoot or set `$env:DOC_SERVICE_FATURA_ROOT."
    exit 1
}

$env:DOC_SERVICE_FATURA_ROOT = $FaturaRoot

$Python = Join-Path $RepoRoot "doc_service\.venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    $Python = "python"
}

$CmdArgs = @("-m", "doc_service.tools.fatura_dev", "--root", $FaturaRoot, $Action)
if ($Action -ne "info") {
    $CmdArgs += @("--split", $Split, "--limit", "$Limit")
    if (-not [string]::IsNullOrWhiteSpace($Templates)) {
        $CmdArgs += @("--templates", $Templates.Trim())
    }
    if ($Action -eq "run" -and -not [string]::IsNullOrWhiteSpace($Report)) {
        $CmdArgs += @("--report", $Report.Trim())
    }
}

Push-Location $RepoRoot
try {
    & $Python @CmdArgs
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
