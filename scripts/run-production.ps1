# Starts the contract RAG API in the PRODUCTION profile against the docker-compose services.
# Prereqs (one-time): docker compose up -d ; schema applied ; model cache + `ollama pull phi3.5` done.
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Set-Location $root
. (Join-Path $PSScriptRoot 'load-env.ps1')
$env:RAG_PROFILE = 'production'
$env:EMBEDDING_CACHE_DIR = Join-Path $root '.model-cache'
$env:EMBEDDING_LOCAL_FILES_ONLY = 'true'
$env:HF_HUB_OFFLINE = '1'
$env:OLLAMA_BASE_URL = 'http://127.0.0.1:11434'
if (-not $env:MINIO_ACCESS_KEY) { $env:MINIO_ACCESS_KEY = $env:MINIO_ROOT_USER }
if (-not $env:MINIO_SECRET_KEY) { $env:MINIO_SECRET_KEY = $env:MINIO_ROOT_PASSWORD }
$env:CELERY_BROKER_URL = 'redis://127.0.0.1:6379/0'
$env:CELERY_RESULT_BACKEND = 'redis://127.0.0.1:6379/1'
# Ingestion runs in-process so one command is enough; set to 'false' and start a worker for async mode.
if (-not $env:CELERY_TASK_ALWAYS_EAGER) { $env:CELERY_TASK_ALWAYS_EAGER = 'true' }
python -m uvicorn rag_service.app.main:app --host 127.0.0.1 --port 8000
