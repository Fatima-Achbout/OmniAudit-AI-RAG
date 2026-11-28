# Fully autonomous driver.
#  1. Opus 5.5 approves (or revises) scripts/tasks.json.
#  2. orchestrator.ps1 runs: Kiro Auto codes, Opus 5.5 judges, orchestrator tests/merges.
#  3. If tasks ended ESCALATED, Opus 5.5 (planner) reads each root escalation, amends tasks.json,
#     the plan is re-approved, the escalated tasks are reset and the loop resumes.
$ErrorActionPreference = 'Continue'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Set-Location $root
$utf8 = New-Object System.Text.UTF8Encoding($false)
$loop = Join-Path $root '.agent-loop'
$countFile = Join-Path $loop 'resolve-count.json'
$maxResolvePerTask = 2

function Invoke-Opus([string]$PromptPath) {
    return (Get-Content -Raw $PromptPath | kiro-cli chat --model claude-opus-5.5 --v2 --no-interactive --trust-all-tools 2>&1 | Out-String)
}

function Approve-Plan {
    $af = Join-Path $loop 'plan-approval.json'
    if (Test-Path $af) { if ((Get-Content $af -Raw | ConvertFrom-Json).sha256 -eq (Get-FileHash -Algorithm SHA256 scripts\tasks.json).Hash) { return $true } }
    for ($i = 1; $i -le 8; $i++) {
        & powershell -NoProfile -ExecutionPolicy Bypass -File scripts\orchestrator.ps1 -ApprovePlan
        if ($LASTEXITCODE -eq 0) { return $true }
        $p = "You are the planner (Claude Opus 5.5). Your independent plan review REJECTED scripts/tasks.json. Read .agent-loop/plan-review.md, project.txt and scripts/tasks.json and fix EVERY listed blocking defect (and cheap minor ones) by editing only scripts/tasks.json (same schema; ids contiguous; deps earlier-only; offline PowerShell 5.1 acceptance commands; the coding agent installs missing pip packages itself). Validate with: powershell -NoProfile -File scripts\orchestrator.ps1 -ValidateOnly. Reply with a short list of changes."
        $pp = Join-Path $loop "prompts\plan-revise-$(Get-Date -Format yyyyMMddHHmmss).md"
        [IO.File]::WriteAllText($pp, $p, $utf8)
        Invoke-Opus $pp | Out-Host
    }
    return $false
}

function Commit-Plan {
    git add scripts/tasks.json 2>$null | Out-Null
    git commit -q -m "chore: task queue amended by planner" 2>$null | Out-Null
}

$cycle = 0
while ($true) {
    $cycle++
    if (-not (Approve-Plan)) { Write-Host 'Plan not approved after 8 Opus revisions; stopping.'; exit 3 }
    Commit-Plan
    & powershell -NoProfile -ExecutionPolicy Bypass -File scripts\orchestrator.ps1
    $orchExit = $LASTEXITCODE
    if ($orchExit -ne 0) { Write-Host "orchestrator exit $orchExit; stopping for inspection."; exit $orchExit }

    # collect root escalations
    $state = Get-Content (Join-Path $loop 'state.json') -Raw | ConvertFrom-Json
    $counts = @{}
    if (Test-Path $countFile) { (Get-Content $countFile -Raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $counts[$_.Name] = [int]$_.Value } }
    $escalated = @(); $roots = @()
    foreach ($p in $state.tasks.PSObject.Properties) {
        if ($p.Value.status -ne 'ESCALATED') { continue }
        $escalated += $p.Name
        $rep = $p.Value.escalation_report
        $blocked = $false
        if ($rep -and (Test-Path $rep)) { $blocked = ((Get-Content $rep -Raw) -match '- Trigger: blocked by escalated dependencies') }
        if (-not $blocked) { $roots += [pscustomobject]@{ Id = $p.Name; Report = $rep } }
    }
    if ($escalated.Count -eq 0) { Write-Host 'All tasks MERGED.'; break }
    $resolvable = @($roots | Where-Object { (($counts[$_.Id]) -as [int]) -lt $maxResolvePerTask })
    if ($resolvable.Count -eq 0) { Write-Host 'Remaining escalations exceeded planner resolution attempts; stopping.'; break }

    $list = ($resolvable | ForEach-Object { "- $($_.Id): escalation report $($_.Report); verdicts and logs under .agent-loop/reports/$($_.Id)/ and .agent-loop/logs/" }) -join "`n"
    $prompt = @"
You are the planner and architect (Claude Opus 5.5). The autonomous loop escalated these tasks:
$list

For each, read the escalation report, the latest verdict/fix-order/test log and the task entry in scripts/tasks.json, plus project.txt (the single source of truth). Decide the root cause and RESOLVE it by editing ONLY scripts/tasks.json: amend the task prompt (state clearly which rule wins when the spec conflicts, and that an earlier implementation may already exist on branch task/<id> and must be adapted, with the tests to add), adjust acceptance_cmd or allowed_paths, or fix dependencies. Do not weaken project.txt requirements or B4 hard rules. If a task is blocked by something that genuinely needs a human (missing hardware, a product decision not derivable from project.txt), do not change it.
Keep the schema (ids unchanged, branch == task/<id>, deps earlier-only). Validate with: powershell -NoProfile -File scripts\orchestrator.ps1 -ValidateOnly.
End your reply with exactly these lines (comma-separated task ids, or 'none'):
RESOLVED: <ids you amended or judged safe to simply retry>
UNRESOLVABLE: <ids needing a human>
"@
    $pp = Join-Path $loop "prompts\resolve-$cycle.md"
    [IO.File]::WriteAllText($pp, $prompt, $utf8)
    $out = Invoke-Opus $pp
    [IO.File]::WriteAllText((Join-Path $loop "prompts\resolve-$cycle.out.txt"), $out, $utf8)
    $unres = @()
    if ($out -match '(?m)^\s*UNRESOLVABLE:\s*(.+)$') { $unres = @($Matches[1] -split '[,\s]+' | Where-Object { $_ -match '^T-\d+' }) }
    $res = @()
    if ($out -match '(?m)^\s*RESOLVED:\s*(.+)$') { $res = @($Matches[1] -split '[,\s]+' | Where-Object { $_ -match '^T-\d+' }) }
    if ($res.Count -eq 0) { Write-Host 'Planner resolved nothing; stopping.'; break }
    foreach ($r in $resolvable) { $counts[$r.Id] = (($counts[$r.Id]) -as [int]) + 1 }
    [IO.File]::WriteAllText($countFile, (($counts | ConvertTo-Json)), $utf8)

    # reset all escalated tasks except those needing a human and their dependents
    $toReset = @($escalated | Where-Object { $unres -notcontains $_ })
    if ($unres.Count -gt 0) {
        $tasksDef = (Get-Content scripts\tasks.json -Raw | ConvertFrom-Json).tasks
        $blockedBy = @{}; foreach ($u in $unres) { $blockedBy[$u] = $true }
        $changed = $true
        while ($changed) { $changed = $false; foreach ($t in $tasksDef) { if (-not $blockedBy[$t.id] -and (@($t.depends_on | Where-Object { $blockedBy[$_] }).Count -gt 0)) { $blockedBy[$t.id] = $true; $changed = $true } } }
        $toReset = @($toReset | Where-Object { -not $blockedBy[$_] })
    }
    if ($toReset.Count -eq 0) { Write-Host 'Nothing left to reset; stopping.'; break }
    Write-Host ("Resetting after planner amendment: " + ($toReset -join ','))
    Commit-Plan
    & powershell -NoProfile -ExecutionPolicy Bypass -File scripts\orchestrator.ps1 -ResetTasks ($toReset -join ',') -SkipPlanApproval
}
exit 0
