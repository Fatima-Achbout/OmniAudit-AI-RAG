<#
.SYNOPSIS
  Live terminal dashboard for the local orchestrator. Reads only .agent-loop/ (state.json, events.log, escalations/)
  plus scripts/tasks.json for the task list. Refreshes every 15 seconds; -Once prints a single frame.
#>
[CmdletBinding()]
param(
    [switch]$Once,
    [int]$RefreshSeconds = 15,
    [string]$RepoRoot,
    [string]$TasksFile
)
$ErrorActionPreference = 'Stop'
if (-not $RepoRoot) { $RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path }
if (-not $TasksFile) { $TasksFile = Join-Path $RepoRoot 'scripts\tasks.json' }
$loop = Join-Path $RepoRoot '.agent-loop'

function Read-Json([string]$path) {
    for ($i = 0; $i -lt 3; $i++) {
        try { return ([IO.File]::ReadAllText($path, [Text.Encoding]::UTF8) | ConvertFrom-Json) }
        catch { Start-Sleep -Milliseconds 200 }
    }
    return $null
}
function Short([object]$s, [int]$n) {
    if ($null -eq $s) { return '-' }
    $t = [string]$s
    if ($t.Length -gt $n) { return $t.Substring(0, $n) }
    return $t
}

function Show-Frame {
    $tasks = @()
    if (Test-Path $TasksFile) {
        $raw = Read-Json $TasksFile
        if ($raw) { if ($raw.tasks) { $tasks = @($raw.tasks) } else { $tasks = @($raw) } }
    }
    $state = $null
    $sf = Join-Path $loop 'state.json'
    if (Test-Path $sf) { $state = Read-Json $sf }

    function Get-St([string]$id) {
        if ($state -and $state.tasks -and $state.tasks.PSObject.Properties[$id]) { return $state.tasks.$id }
        return $null
    }
    $counts = @{ MERGED = 0; ESCALATED = 0; IN_PROGRESS = 0; FIX_REQUIRED = 0; QUEUED = 0 }
    foreach ($t in $tasks) {
        $s = Get-St $t.id
        $status = 'QUEUED'; if ($s -and $s.status) { $status = [string]$s.status }
        if ($counts.ContainsKey($status)) { $counts[$status]++ } else { $counts[$status] = 1 }
    }
    $total = $tasks.Count
    $remaining = $total - $counts.MERGED - $counts.ESCALATED

    Write-Host 'AUTONOMOUS PROJECT EXECUTION' -ForegroundColor Cyan
    Write-Host ("Updated: {0}   (state: {1})" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $(if ($state) { $state.updated } else { 'no state yet' }))
    Write-Host ''
    Write-Host ("MERGED:       {0} / {1}" -f $counts.MERGED, $total)
    Write-Host ("ESCALATED:    {0}" -f $counts.ESCALATED)
    Write-Host ("IN PROGRESS:  {0}" -f $counts.IN_PROGRESS)
    Write-Host ("FIX REQUIRED: {0}" -f $counts.FIX_REQUIRED)
    Write-Host ("QUEUED:       {0}" -f $counts.QUEUED)
    Write-Host ("REMAINING:    {0}" -f $remaining)
    Write-Host ''
    Write-Host ('{0,-8} | {1,-5} | {2,-8} | {3,-9} | {4,-8} | {5,-12} | {6}' -f 'TASK ID', 'ROUND', 'SHA', 'TEST EXIT', 'VERDICT', 'STATUS', 'NEXT ACTION') -ForegroundColor Yellow
    foreach ($t in $tasks) {
        $s = Get-St $t.id
        if ($s) {
            $sha = $s.latest_commit; if ($s.merge_sha) { $sha = $s.merge_sha }
            $line = '{0,-8} | {1,-5} | {2,-8} | {3,-9} | {4,-8} | {5,-12} | {6}' -f $t.id, (Short $s.round 5), (Short $sha 8), (Short $s.test_exit 9), (Short $s.verdict 8), (Short $s.status 12), (Short $s.next_action 60)
        } else {
            $line = '{0,-8} | {1,-5} | {2,-8} | {3,-9} | {4,-8} | {5,-12} | {6}' -f $t.id, '-', '-', '-', '-', 'QUEUED', 'waiting'
        }
        $color = 'Gray'
        if ($s) { switch ([string]$s.status) { 'MERGED' { $color = 'Green' } 'ESCALATED' { $color = 'Red' } 'IN_PROGRESS' { $color = 'Cyan' } 'FIX_REQUIRED' { $color = 'Yellow' } } }
        Write-Host $line -ForegroundColor $color
    }
    Write-Host ''
    Write-Host 'RECENT EVENTS (last 10)' -ForegroundColor Cyan
    $ev = Join-Path $loop 'events.log'
    if (Test-Path $ev) {
        $lines = @(Get-Content $ev -Tail 10 -Encoding UTF8)
        foreach ($l in $lines) {
            try { $e = $l | ConvertFrom-Json; Write-Host ("{0}  {1,-7} {2} -> {3}  {4}" -f $e.ts, $e.task, $(if ($e.from) { $e.from } else { '-' }), $(if ($e.to) { $e.to } else { '-' }), $e.msg) }
            catch { Write-Host $l }
        }
    } else { Write-Host '(none)' }
    Write-Host ''
    Write-Host 'ESCALATIONS' -ForegroundColor Red
    $found = $false
    if ($state -and $state.tasks) {
        foreach ($p in $state.tasks.PSObject.Properties) {
            if ($p.Value.status -eq 'ESCALATED') {
                $found = $true
                Write-Host ("{0}  reason: {1}  last round: {2}  report: {3}" -f $p.Name, (Short $p.Value.last_error 80), $p.Value.round, $p.Value.escalation_report)
            }
        }
    }
    $ed = Join-Path $loop 'escalations'
    if (Test-Path $ed) {
        foreach ($f in Get-ChildItem $ed -Filter *.md) {
            $trigger = ((Select-String -Path $f.FullName -Pattern '^- Trigger:' -List | Select-Object -First 1).Line)
            Write-Host ("  {0}  {1}" -f $f.FullName, $trigger); $found = $true
        }
    }
    if (-not $found) { Write-Host '(none)' }
    Write-Host ''
    Write-Host 'ACTIVE AGENT' -ForegroundColor Cyan
    if ($state -and $state.active) {
        $a = $state.active
        Write-Host ("Task: {0}  Phase: {1}  Agent: {2}  Model: {3}  Round: {4}  Last activity: {5}" -f $a.task, $a.phase, $a.agent, $a.model, $a.round, $a.last_activity)
    } else { Write-Host '(idle)' }
}

while ($true) {
    if (-not $Once) { Clear-Host }
    Show-Frame
    if ($Once) { break }
    Start-Sleep -Seconds $RefreshSeconds
}
