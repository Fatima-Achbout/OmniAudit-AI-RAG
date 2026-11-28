# Infrastructure test for orchestrator.ps1 / monitor.ps1 in a DISPOSABLE repo with a FAKE kiro-cli.
# Nothing here touches the real project repository.
$ErrorActionPreference = 'Stop'
$here = Split-Path $MyInvocation.MyCommand.Path -Parent
$scripts = (Resolve-Path (Join-Path $here '..')).Path
$base = Join-Path $env:TEMP 'agent-loop-infra-test'
if (Test-Path $base) { Remove-Item $base -Recurse -Force }
New-Item -ItemType Directory -Force $base | Out-Null
$repo = Join-Path $base 'repo'
New-Item -ItemType Directory -Force (Join-Path $repo 'scripts') | Out-Null
Copy-Item (Join-Path $scripts 'orchestrator.ps1'), (Join-Path $scripts 'monitor.ps1') (Join-Path $repo 'scripts')
Set-Content (Join-Path $repo 'project.txt') 'dummy project'
Set-Content (Join-Path $repo '.gitignore') ".agent-loop/`n.kiro/"
$tasks = @()
function Add-T($id, $deps, $max) {
    $script:tasks += [ordered]@{
        id = $id; title = "test $id"; branch = "task/$id"; depends_on = @($deps)
        allowed_paths = @("src/$id.txt", 'tests/'); max_rounds = $max
        acceptance_cmd = "if ((Get-Content src/$id.txt -Raw).Trim() -eq 'ok') { exit 0 } else { Write-Output 'content wrong'; exit 1 }"
        prompt = "Create src/$id.txt containing ok."
    }
}
Add-T 'T-001' @() 3; Add-T 'T-002' @('T-001') 3; Add-T 'T-003' @('T-001') 3; Add-T 'T-004' @() 2
Add-T 'T-005' @('T-004') 3; Add-T 'T-006' @() 3; Add-T 'T-007' @() 3; Add-T 'T-008' @() 3
([ordered]@{ project = 'infra-test'; tasks = $tasks } | ConvertTo-Json -Depth 8) | Set-Content (Join-Path $repo 'scripts\tasks.json')
Push-Location $repo
git init -q -b main; git add -A; git commit -q -m init
Pop-Location

$env:AGENT_LOOP_KIRO_CLI = Join-Path $here 'fake-kiro-cli.ps1'
$env:FAKE_STATE_DIR = Join-Path $base 'fake-state'
$results = New-Object System.Collections.ArrayList
function Check([string]$name, [bool]$ok, [string]$detail = '') {
    [void]$results.Add([pscustomobject]@{ Name = $name; Ok = $ok; Detail = $detail })
    Write-Host ("{0}  {1} {2}" -f $(if ($ok) { 'PASS' } else { 'FAIL' }), $name, $detail) -ForegroundColor $(if ($ok) { 'Green' } else { 'Red' })
}
$orch = Join-Path $repo 'scripts\orchestrator.ps1'
function Run-Orch([string[]]$extra) {
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $orch -SkipPlanApproval -CodingTimeoutMinutes 0.12 -PollIntervalSeconds 1 -MaxWaitPolls 2 @extra 2>&1 | Out-String
    return [pscustomobject]@{ Out = $out; Code = $LASTEXITCODE }
}
function Get-St { Get-Content (Join-Path $repo '.agent-loop\state.json') -Raw | ConvertFrom-Json }

# 1 schema validation, circular deps, bad schema
$r = Run-Orch @('-ValidateOnly'); Check 'schema valid' ($r.Code -eq 0) $r.Out.Trim()
$bad = Get-Content (Join-Path $repo 'scripts\tasks.json') -Raw | ConvertFrom-Json
$bad.tasks[0].depends_on = @('T-005'); $bad.tasks[3].depends_on = @('T-005')
$badFile = Join-Path $base 'cyclic.json'; $bad | ConvertTo-Json -Depth 8 | Set-Content $badFile
$r = Run-Orch @('-ValidateOnly', '-TasksFile', $badFile); Check 'circular dependency detected' ($r.Code -eq 2 -and $r.Out -match 'circular') ($r.Out.Trim() -replace "\s+", ' ')
$bad2 = Get-Content (Join-Path $repo 'scripts\tasks.json') -Raw | ConvertFrom-Json
$bad2.tasks[0].allowed_paths = @('../evil'); $bad2.tasks[1].branch = 'x'
$bad2File = Join-Path $base 'bad2.json'; $bad2 | ConvertTo-Json -Depth 8 | Set-Content $bad2File
$r = Run-Orch @('-ValidateOnly', '-TasksFile', $bad2File); Check 'unsafe path / branch mismatch rejected' ($r.Code -eq 2 -and $r.Out -match 'unsafe allowed path' -and $r.Out -match 'branch must be')

# 2 plan approval gate (no -SkipPlanApproval)
$out = & powershell -NoProfile -File $orch 2>&1 | Out-String
Check 'refuses to run without plan approval' ($LASTEXITCODE -eq 3 -and $out -match 'not been approved')

# 3 dry run changes nothing
$headBefore = git -C $repo rev-parse HEAD
$r = Run-Orch @('-DryRun')
Check 'dry run lists plan' ($r.Code -eq 0 -and $r.Out -match 'DRY RUN' -and $r.Out -match 'T-008')
Check 'dry run left no state/worktrees' (-not (Test-Path (Join-Path $repo '.agent-loop\state.json')) -and -not (Test-Path (Join-Path $base 'repo-worktree-T-001')) -and ((git -C $repo rev-parse HEAD) -eq $headBefore))

# 4 -TaskId with unmet prerequisite
$r = Run-Orch @('-TaskId', 'T-002'); Check '-TaskId validates prerequisites' ($r.Code -eq 1 -and $r.Out -match 'Prerequisites')

# 5 -Once runs exactly one round of one task then stops (T-001 merges)
$r = Run-Orch @('-Once')
$s = Get-St
Check '-Once: T-001 merged in one cycle' ($s.tasks.'T-001'.status -eq 'MERGED' -and $s.tasks.'T-002'.status -eq 'QUEUED') "T-001=$($s.tasks.'T-001'.status) T-002=$($s.tasks.'T-002'.status)"
$mergeParents = (git -C $repo log -1 --format=%P main) -split ' '
Check 'merge is --no-ff (two parents)' ($mergeParents.Count -eq 2)
Check 'merged SHA == tested SHA' ($s.tasks.'T-001'.tested_sha -eq (git -C $repo rev-parse "main^2"))
Check 'task worktree cleaned after merge' (-not (Test-Path (Join-Path $base 'repo-worktree-T-001')))

# 6 monitor -Once
$m = & powershell -NoProfile -File (Join-Path $repo 'scripts\monitor.ps1') -Once 2>&1 | Out-String
Check 'monitor renders sections' ($m -match 'AUTONOMOUS PROJECT EXECUTION' -and $m -match 'MERGED:\s+1 / 8' -and $m -match 'RECENT EVENTS' -and $m -match 'ACTIVE AGENT' -and $m -match 'TASK ID')

# 7 full run
$r = Run-Orch @()
$s = Get-St
$st = @{}; foreach ($p in $s.tasks.PSObject.Properties) { $st[$p.Name] = $p.Value }
Check 'T-002 fix cycle: FAIL then PASS -> MERGED round 2' ($st['T-002'].status -eq 'MERGED' -and $st['T-002'].round -eq 2) "status=$($st['T-002'].status) round=$($st['T-002'].round)"
Check 'T-002 verdict/fix-order files saved' ((Test-Path (Join-Path $repo '.agent-loop\reports\T-002\r1-verdict.md')) -and (Test-Path (Join-Path $repo '.agent-loop\reports\T-002\r1-fix-order.md')) -and (Test-Path (Join-Path $repo '.agent-loop\reports\T-002\r1-test.log')))
Check 'T-003 path violation rejected, then fixed, outside.txt never merged' ($st['T-003'].status -eq 'MERGED' -and $st['T-003'].round -eq 2 -and -not (Test-Path (Join-Path $repo 'outside.txt'))) "status=$($st['T-003'].status) round=$($st['T-003'].round)"
Check 'T-004 escalated after max_rounds' ($st['T-004'].status -eq 'ESCALATED' -and (Test-Path (Join-Path $repo '.agent-loop\escalations\T-004-r2.md')))
Check 'T-004 never merged' (-not ((git -C $repo branch --merged main) -match 'task/T-004'))
Check 'T-005 escalated because dependency escalated' ($st['T-005'].status -eq 'ESCALATED')
Check 'T-006 judge ESCALATE honoured' ($st['T-006'].status -eq 'ESCALATED')
Check 'T-007 malformed judge output retried, not treated as PASS' ($st['T-007'].status -eq 'MERGED' -and ((Get-Content (Join-Path $repo '.agent-loop\events.log') -Raw) -match 'judge output invalid'))
Check 'T-008 coder timeout handled then recovered' ($st['T-008'].status -eq 'MERGED' -and ((Get-Content (Join-Path $repo '.agent-loop\events.log') -Raw) -match 'Kiro Auto invocation failed'))
Check 'final exit code 0 and summary written' ($r.Code -eq 0 -and (Test-Path (Join-Path $repo '.agent-loop\final-report.md')))
$calls = Get-Content (Join-Path $env:FAKE_STATE_DIR 'calls.log')
Check 'coder always ran in task worktree, judge in QA sandbox' ((@($calls | Where-Object { $_ -match 'model=auto' -and $_ -notmatch 'repo-worktree-T-' }).Count -eq 0) -and (@($calls | Where-Object { $_ -match 'claude-opus-5.5' -and $_ -notmatch 'repo-qa-sandbox' }).Count -eq 0))
Check 'no unrelated branch deleted' (@(git -C $repo branch --list 'task/*').Count -ge 7)
Check 'main tree clean and .agent-loop untracked' ("$(git -C $repo status --porcelain)".Trim() -eq '' -and @(git -C $repo ls-files | Where-Object { $_ -match 'agent-loop' }).Count -eq 0)

# 8 restart recovery: simulate crash mid-task by resetting T-001-like new task state
$tj = Get-Content (Join-Path $repo 'scripts\tasks.json') -Raw | ConvertFrom-Json
$extra = [ordered]@{ id = 'T-009'; title = 'recovery'; branch = 'task/T-009'; depends_on = @('T-001'); allowed_paths = @('src/T-009.txt'); max_rounds = 3
    acceptance_cmd = "if ((Get-Content src/T-009.txt -Raw).Trim() -eq 'ok') { exit 0 } else { exit 1 }"; prompt = 'Create src/T-009.txt containing ok.' }
$tj.tasks += [pscustomobject]$extra
$tj | ConvertTo-Json -Depth 8 | Set-Content (Join-Path $repo 'scripts\tasks.json')
git -C $repo add -A; git -C $repo commit -q -m 'add T-009'
$s = Get-St
$s.tasks | Add-Member -NotePropertyName 'T-009' -NotePropertyValue ([pscustomobject]@{ task_id = 'T-009'; status = 'IN_PROGRESS'; phase = 'CODING'; round = 1; attempts = 1; coding_failures = 0; judge_failures = 0; resyncs = 0; violations = @(); notes = @() }) -Force
$s | ConvertTo-Json -Depth 12 | Set-Content (Join-Path $repo '.agent-loop\state.json')
$r = Run-Orch @('-TaskId', 'T-009')
$s = Get-St
Check 'restart recovery resumes IN_PROGRESS task' ($s.tasks.'T-009'.status -eq 'MERGED' -and $r.Out -match 'resuming after interruption') "status=$($s.tasks.'T-009'.status)"

# 9 dirty main defers merge (never overwrites developer work)
$tj = Get-Content (Join-Path $repo 'scripts\tasks.json') -Raw | ConvertFrom-Json
$tj.tasks += [pscustomobject]([ordered]@{ id = 'T-010'; title = 'dirty main'; branch = 'task/T-010'; depends_on = @(); allowed_paths = @('src/T-010.txt'); max_rounds = 3
    acceptance_cmd = "if ((Get-Content src/T-010.txt -Raw).Trim() -eq 'ok') { exit 0 } else { exit 1 }"; prompt = 'Create src/T-010.txt containing ok.' })
$tj | ConvertTo-Json -Depth 8 | Set-Content (Join-Path $repo 'scripts\tasks.json')
git -C $repo add -A; git -C $repo commit -q -m 'add T-010'
Add-Content (Join-Path $repo 'project.txt') 'developer edit in progress'
$r = Run-Orch @('-TaskId', 'T-010')
$s = Get-St
Check 'dirty main: merge deferred, dev edit preserved' ($s.tasks.'T-010'.status -eq 'IN_PROGRESS' -and $s.tasks.'T-010'.next_action -match 'WAIT' -and (Get-Content (Join-Path $repo 'project.txt') -Raw) -match 'developer edit') $s.tasks.'T-010'.next_action
git -C $repo checkout -q -- project.txt
$r = Run-Orch @('-TaskId', 'T-010')
$s = Get-St
Check 'clean main: deferred task then merges' ($s.tasks.'T-010'.status -eq 'MERGED') $s.tasks.'T-010'.status

$fail = @($results | Where-Object { -not $_.Ok }).Count
Write-Host ("`nTOTAL {0}  PASSED {1}  FAILED {2}" -f $results.Count, ($results.Count - $fail), $fail)
exit $(if ($fail) { 1 } else { 0 })
