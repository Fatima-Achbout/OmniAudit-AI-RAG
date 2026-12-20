# Starts the Celery worker of doc_service (asynchronous extraction, docs/queue.md), next to the API
# started with run-doc-service.ps1 -Queue. Needs the compose's Redis and MinIO:
#   docker compose up -d redis minio
# Usage, from the repository root, with DOC_SERVICE_MINIO_ACCESS_KEY / _SECRET_KEY set:
#   powershell -ExecutionPolicy Bypass -File doc_service\scripts\run-doc-worker.ps1
#   ... -Model              ask the local Ollama for the fields the rules miss (as the API)
# One extraction at a time (--pool solo): OCR uses the CPU fully, and Celery's process pool is
# not supported on Windows. Settings already in the environment win.
param([switch]$Model)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
Set-Location $root
. (Join-Path $root 'scripts\load-env.ps1')

$celery = Join-Path $root 'doc_service\.venv\Scripts\celery.exe'
if (-not (Test-Path $celery)) { $celery = 'celery' }

$env:DOC_SERVICE_QUEUE = 'celery'
if (-not $env:DOC_SERVICE_STORAGE) { $env:DOC_SERVICE_STORAGE = 'minio' }
if (-not $env:DOC_SERVICE_MINIO_ENDPOINT) { $env:DOC_SERVICE_MINIO_ENDPOINT = '127.0.0.1:9000' }
if (-not $env:DOC_SERVICE_MINIO_ACCESS_KEY) { $env:DOC_SERVICE_MINIO_ACCESS_KEY = $env:MINIO_ROOT_USER }
if (-not $env:DOC_SERVICE_MINIO_SECRET_KEY) { $env:DOC_SERVICE_MINIO_SECRET_KEY = $env:MINIO_ROOT_PASSWORD }
if (-not $env:DOC_SERVICE_MINIO_ACCESS_KEY -or -not $env:DOC_SERVICE_MINIO_SECRET_KEY) {
    Write-Error 'Set DOC_SERVICE_MINIO_ACCESS_KEY and DOC_SERVICE_MINIO_SECRET_KEY in .env first.'
}
if ($Model -and -not $env:DOC_SERVICE_LLM_FALLBACK) { $env:DOC_SERVICE_LLM_FALLBACK = 'true' }
if ($env:DOC_SERVICE_LLM_FALLBACK -eq 'true' -and -not $env:DOC_SERVICE_OLLAMA_URL) {
    $env:DOC_SERVICE_OLLAMA_URL = 'http://127.0.0.1:11434'
}

Write-Host "doc_service worker (storage: $env:DOC_SERVICE_STORAGE, local model: $(if ($env:DOC_SERVICE_LLM_FALLBACK -eq 'true') { 'on' } else { 'off' }))"
& $celery -A doc_service.app.worker:celery_app worker --pool solo --concurrency 1 -Q doc_service --loglevel INFO
