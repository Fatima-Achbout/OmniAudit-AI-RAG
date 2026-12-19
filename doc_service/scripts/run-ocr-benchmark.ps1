param(
    [ValidateSet("fatura", "scanned")]
    [string]$Dataset = "fatura",
    [ValidateSet("train", "dev", "test")]
    [string]$Split = "dev",
    [int]$Limit = 20,
    [string]$Models = "all",
    [string]$FaturaRoot = "C:\Users\Moaad\Desktop\Projects\FATURA\invoices_dataset_final",
    [switch]$List,
    [switch]$Notify
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

$Python = Join-Path $RepoRoot "doc_service\.venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    $Python = "python"
}

if ($List) {
    & $Python -m doc_service.tools.benchmark_ocr --list
    exit $LASTEXITCODE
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
