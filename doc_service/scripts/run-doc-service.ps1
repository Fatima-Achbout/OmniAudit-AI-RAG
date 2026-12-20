# Starts doc_service (document extraction API) on the host, next to rag_service (port 8000).
# Usage, from the repository root:
#   powershell -ExecutionPolicy Bypass -File doc_service\scripts\run-doc-service.ps1
#   ... -Storage minio      keep results in the compose's MinIO (docker compose up -d minio);
#                           DOC_SERVICE_MINIO_ACCESS_KEY / _SECRET_KEY must be set beforehand
#   ... -Model              ask the local Ollama (phi3.5:3.8b pulled) for the fields the rules miss
#   ... -Queue              also accept POST /documents/extract/async (docker compose up -d redis
#                           minio; storage minio; start the worker with run-doc-worker.ps1)
# Settings already in the environment win; see doc_service/docs/api.md for all of them.
param(
    [int]$Port = 8001,
    [ValidateSet('memory', 'minio')][string]$Storage = 'memory',
    [switch]$Model,
    [switch]$Queue
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
Set-Location $root
. (Join-Path $root 'scripts\load-env.ps1')

$python = Join-Path $root 'doc_service\.venv\Scripts\python.exe'
if (-not (Test-Path $python)) { $python = 'python' }

if ($Queue -and -not $env:DOC_SERVICE_QUEUE) { $env:DOC_SERVICE_QUEUE = 'celery' }
if ($env:DOC_SERVICE_QUEUE -eq 'celery' -and $env:DOC_SERVICE_CELERY_EAGER -ne 'true') { $Storage = 'minio' }
if (-not $env:DOC_SERVICE_STORAGE) { $env:DOC_SERVICE_STORAGE = $Storage }
if ($env:DOC_SERVICE_STORAGE -eq 'minio') {
    if (-not $env:DOC_SERVICE_MINIO_ENDPOINT) { $env:DOC_SERVICE_MINIO_ENDPOINT = '127.0.0.1:9000' }
    if (-not $env:DOC_SERVICE_MINIO_ACCESS_KEY) { $env:DOC_SERVICE_MINIO_ACCESS_KEY = $env:MINIO_ROOT_USER }
    if (-not $env:DOC_SERVICE_MINIO_SECRET_KEY) { $env:DOC_SERVICE_MINIO_SECRET_KEY = $env:MINIO_ROOT_PASSWORD }
    if (-not $env:DOC_SERVICE_MINIO_ACCESS_KEY -or -not $env:DOC_SERVICE_MINIO_SECRET_KEY) {
        Write-Error 'Set DOC_SERVICE_MINIO_ACCESS_KEY and DOC_SERVICE_MINIO_SECRET_KEY in .env first.'
    }
}
if ($Model -and -not $env:DOC_SERVICE_LLM_FALLBACK) { $env:DOC_SERVICE_LLM_FALLBACK = 'true' }
if ($env:DOC_SERVICE_LLM_FALLBACK -eq 'true' -and -not $env:DOC_SERVICE_OLLAMA_URL) {
    $env:DOC_SERVICE_OLLAMA_URL = 'http://127.0.0.1:11434'
}

$queueMode = if ($env:DOC_SERVICE_QUEUE -eq 'celery') { 'celery' } else { 'off' }
$keyMode = if ($env:DOC_SERVICE_API_KEY) { 'asked' } else { 'off' }
Write-Host "doc_service on http://127.0.0.1:$Port (storage: $env:DOC_SERVICE_STORAGE, queue: $queueMode, service key: $keyMode, local model: $(if ($env:DOC_SERVICE_LLM_FALLBACK -eq 'true') { 'on' } else { 'off' }))"
& $python -m uvicorn doc_service.app.main:app --host 127.0.0.1 --port $Port
