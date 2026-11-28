# Fully autonomous driver: Opus reviews/revises the plan until approved, then the orchestrator runs
# Kiro Auto (coder) and Opus 5.5 (judge) until every task is MERGED or ESCALATED.
$ErrorActionPreference = 'Continue'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Set-Location $root
for ($i = 1; $i -le 8; $i++) {
    & powershell -NoProfile -ExecutionPolicy Bypass -File scripts\orchestrator.ps1 -ApprovePlan
    if ($LASTEXITCODE -eq 0) { break }
    if ($i -eq 8) { Write-Host 'Plan not approved after 8 Opus revisions; stopping.'; exit 3 }
    $p = "You are the planner (Claude Opus 5.5). Your independent plan review REJECTED scripts/tasks.json. Read .agent-loop/plan-review.md, project.txt and scripts/tasks.json and fix EVERY listed blocking defect and, where cheap, the minor ones by editing only scripts/tasks.json (same schema; ids contiguous; deps earlier-only; offline PowerShell 5.1 acceptance commands; the coding agent installs missing pip packages itself). Validate with: powershell -NoProfile -File scripts\orchestrator.ps1 -ValidateOnly. Then commit nothing; reply with a short list of changes."
    [IO.File]::WriteAllText("$root\.agent-loop\prompts\plan-revise-$i.md", $p)
    Get-Content -Raw ".agent-loop\prompts\plan-revise-$i.md" | kiro-cli chat --model claude-opus-5.5 --v2 --no-interactive --trust-all-tools
}
git add scripts/tasks.json 2>$null; git commit -q -m "chore: approved task queue" 2>$null
& powershell -NoProfile -ExecutionPolicy Bypass -File scripts\orchestrator.ps1
exit $LASTEXITCODE