param(
    [string]$PytestArgs = "-q",
    [string]$OutFile = "rag_service\docs\rag_tests_latest.md",
    [switch]$Notify
)

$ErrorActionPreference = "Continue"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

$Python = Join-Path $RepoRoot "rag_service\.venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    $Python = "python"
}

$Timestamp = (Get-Date).ToUniversalTime().ToString("yyyy-MM-dd HH:mm:ss UTC")
$ArgList = @("-m", "pytest", "rag_service\tests")
if ($PytestArgs.Trim() -ne "") {
    $ArgList += ($PytestArgs.Trim() -split "\s+")
}

$OutputLines = & $Python @ArgList 2>&1
$ExitCode = $LASTEXITCODE

$OutputLines | ForEach-Object { Write-Host $_ }

$StatusText = if ($ExitCode -eq 0) { "PASSED" } else { "FAILED (exit code $ExitCode)" }
$RawText = ($OutputLines | Out-String).TrimEnd()

$Markdown = @(
    "# rag_service Test Suite Latest Run",
    "",
    "- **Updated:** ``$Timestamp`` *(overwritten automatically on every run)*",
    "- **Command:** ``$Python $($ArgList -join ' ')``",
    "- **Status:** **$StatusText**",
    "",
    "## Pytest Output",
    "",
    '```text',
    $RawText,
    '```'
) -join "`r`n"

$OutPath = Join-Path $RepoRoot $OutFile
$OutDir = Split-Path -Parent $OutPath
if (-not (Test-Path $OutDir)) {
    New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
}
[System.IO.File]::WriteAllText($OutPath, $Markdown + "`r`n", [System.Text.Encoding]::UTF8)
Write-Host ""
Write-Host "Updated latest test report (overwritten): $OutPath"

if ($Notify) {
    [System.Media.SystemSounds]::Exclamation.Play()
}

exit $ExitCode
