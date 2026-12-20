param(
    [ValidateSet("fatura", "scanned")]
    [string]$Dataset = "fatura",
    [ValidateSet("train", "dev", "test")]
    [string]$Split = "dev",
    [int]$Limit = 20,
    [string]$Models = "all",
    [string]$FaturaRoot = "",
    [switch]$List,
    [switch]$Notify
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

$Python = Join-Path $RepoRoot "doc_service\.venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    $Python = "python"
}

Push-Location $RepoRoot
try {
    if ($List) {
        & $Python -m doc_service.tools.benchmark_ocr --list
        exit $LASTEXITCODE
    }

    if ($Dataset -eq "fatura" -and -not (Test-Path $FaturaRoot)) {
        Write-Error "FATURA dataset not found at '$FaturaRoot'. Pass -FaturaRoot or set `$env:DOC_SERVICE_FATURA_ROOT."
        exit 1
    }

    $CmdArgs = @(
        "-m", "doc_service.tools.benchmark_ocr",
        "--dataset", $Dataset,
        "--split", $Split,
        "--limit", "$Limit",
        "--models", $Models,
        "--root", $FaturaRoot
    )

    & $Python @CmdArgs
    $ExitCode = $LASTEXITCODE

    if ($Notify) {
        [System.Media.SystemSounds]::Exclamation.Play()
    }

    exit $ExitCode
} finally {
    Pop-Location
}
