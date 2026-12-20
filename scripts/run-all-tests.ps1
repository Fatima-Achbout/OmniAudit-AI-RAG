param(
    [switch]$Notify
)

$ErrorActionPreference = "Continue"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")

Push-Location $RepoRoot
try {
    & python "scripts\run_system_test.py"
    $code = $LASTEXITCODE
    if ($Notify) {
        [System.Media.SystemSounds]::Exclamation.Play()
    }
    exit $code
} finally {
    Pop-Location
}
