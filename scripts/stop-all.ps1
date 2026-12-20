$ErrorActionPreference = "SilentlyContinue"
$Ports = @(8000, 8001, 8002, 8003, 5173)

foreach ($port in $Ports) {
    $conns = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
    foreach ($c in $conns) {
        if ($c.OwningProcess -gt 0) {
            Stop-Process -Id $c.OwningProcess -Force -ErrorAction SilentlyContinue
            Write-Host "[STOPPED] Port $port (PID $($c.OwningProcess))" -ForegroundColor Yellow
        }
    }
}

$celeryProcs = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object { $_.CommandLine -like "*rag_service.app.tasks.celery_app*" }
foreach ($p in $celeryProcs) {
    Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
    Write-Host "[STOPPED] Celery worker (PID $($p.ProcessId))" -ForegroundColor Yellow
}

Write-Host "All OmniAudit services stopped." -ForegroundColor Green
