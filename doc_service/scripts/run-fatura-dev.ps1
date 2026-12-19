param(
    [ValidateSet("info", "export-pdfs", "run")]
    [string]$Action = "info",
    [ValidateSet("train", "dev", "test")]
    [string]$Split = "dev",
    [int]$Limit = 20,
    [string]$FaturaRoot = "C:\Users\Moaad\Desktop\Projects\FATURA\invoices_dataset_final",
    [string]$Templates = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

$env:DOC_SERVICE_FATURA_ROOT = $FaturaRoot

$Python = Join-Path $RepoRoot "doc_service\.venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    $Python = "python"
}

$CmdArgs = @("-m", "doc_service.tools.fatura_dev", "--root", $FaturaRoot, $Action)
if ($Action -ne "info") {
    $CmdArgs += @("--split", $Split, "--limit", "$Limit")
    if ($Templates -ne "") {
        $CmdArgs += @("--templates", $Templates)
    }
}

& $Python @CmdArgs
exit $LASTEXITCODE
