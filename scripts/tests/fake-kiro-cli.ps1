# Fake kiro-cli used ONLY to test the orchestrator infrastructure in a disposable repository.
# Behaviour is keyed on the task id found in the prompt. Not used for the real project.
$argv = $args
$model = ''
for ($i = 0; $i -lt $argv.Count; $i++) { if ($argv[$i] -eq '--model') { $model = $argv[$i + 1] } }
$prompt = [Console]::In.ReadToEnd()
$stateDir = $env:FAKE_STATE_DIR
if (-not (Test-Path $stateDir)) { New-Item -ItemType Directory -Force $stateDir | Out-Null }
Add-Content -Path (Join-Path $stateDir 'calls.log') -Value ("{0} model={1} cwd={2}" -f (Get-Date -Format o), $model, (Get-Location).Path)

$tid = ''
if ($prompt -match '## TASK (T-\d+)') { $tid = $Matches[1] }
$round = 1
if ($prompt -match '## TASK T-\d+ (?:- )?round (\d+)') { $round = [int]$Matches[1] }
function Bump([string]$key) {
    $f = Join-Path $stateDir $key
    $n = 0; if (Test-Path $f) { $n = [int](Get-Content $f) }
    $n++; Set-Content $f $n; return $n
}

if ($model -eq 'auto') {
    $n = Bump "coder-$tid"
    if ($tid -eq 'T-008' -and $n -eq 1) { Start-Sleep -Seconds 120 }   # simulate hang -> orchestrator timeout
    $content = 'ok'
    if ($tid -eq 'T-002' -and $round -eq 1) { $content = 'bad' }
    if ($tid -eq 'T-004') { $content = 'bad' }
    New-Item -ItemType Directory -Force src | Out-Null
    Set-Content -Path "src/$tid.txt" -Value $content
    if ($tid -eq 'T-003' -and $round -eq 1) { Set-Content -Path 'outside.txt' -Value 'unauthorized' }
    Write-Output "Implemented $tid round $round. Modified src/$tid.txt"
    exit 0
}

if ($model -eq 'claude-opus-5.5') {
    $n = Bump "judge-$tid"
    if ($prompt -match 'PLAN_VERDICT') { Write-Output 'PLAN_VERDICT: APPROVED'; exit 0 }
    $sha = ''
    if ($prompt -match 'Implementation SHA[^:]*: ([0-9a-f]{40})') { $sha = $Matches[1] }
    $exit = -99
    if ($prompt -match 'Acceptance exit code: (-?\d+)') { $exit = [int]$Matches[1] }
    if ($tid -eq 'T-007' -and $n -eq 1) { Write-Output 'I think this looks fine.'; exit 0 }   # malformed first answer
    if ($tid -eq 'T-006') { Write-Output "VERDICT: ESCALATE`n`nREASON:`nRequirement contradicts project.txt (simulated)."; exit 0 }
    if ($exit -eq 0) { Write-Output "VERDICT: PASS`nAPPROVED_SHA: $sha`nSUMMARY: ok"; exit 0 }
    Write-Output "VERDICT: FAIL`n`nROOT_CAUSE:`nsrc/$tid.txt content is not ok.`n`nFAILED_REQUIREMENTS:`nacceptance`n`nFIX_ORDER:`n1. File: src/$tid.txt`n   Required change: write 'ok'.`n`nREQUIRED_TESTS:`nnone"
    exit 0
}
Write-Error "unknown model '$model'"
exit 9
