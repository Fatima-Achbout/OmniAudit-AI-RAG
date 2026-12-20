$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$envFile = Join-Path $root '.env'

if (-not (Test-Path -LiteralPath $envFile -PathType Leaf)) {
    throw 'Root .env is missing. Copy .env.example to .env and fill the local credentials.'
}

$lineNumber = 0
foreach ($line in [IO.File]::ReadAllLines($envFile)) {
    $lineNumber++
    $trimmed = $line.Trim()
    if (-not $trimmed -or $trimmed.StartsWith('#')) { continue }
    if ($line -notmatch '^\s*([A-Za-z_][A-Za-z0-9_]*)=(.*)$') {
        throw "Invalid .env entry on line $lineNumber."
    }

    $name = $Matches[1]
    $value = $Matches[2]
    if ($value.Length -ge 2 -and
        (($value.StartsWith('"') -and $value.EndsWith('"')) -or
         ($value.StartsWith("'") -and $value.EndsWith("'")))) {
        $value = $value.Substring(1, $value.Length - 2)
    } else {
        $value = $value.Trim()
    }

    $current = [Environment]::GetEnvironmentVariable($name, 'Process')
    if ([string]::IsNullOrEmpty($current)) {
        [Environment]::SetEnvironmentVariable($name, $value, 'Process')
    }
}

if (-not $env:PLATFORM_DATABASE_URL -and $env:POSTGRES_PASSWORD) {
    $user = [Uri]::EscapeDataString($env:POSTGRES_USER)
    $password = [Uri]::EscapeDataString($env:POSTGRES_PASSWORD)
    $database = [Uri]::EscapeDataString($env:POSTGRES_DB)
    $env:PLATFORM_DATABASE_URL = "postgresql+psycopg://$($user):$($password)@127.0.0.1:5433/$($database)"
}

if (-not $env:PG_DSN -and $env:POSTGRES_PASSWORD) {
    $user = [Uri]::EscapeDataString($env:POSTGRES_USER)
    $password = [Uri]::EscapeDataString($env:POSTGRES_PASSWORD)
    $database = [Uri]::EscapeDataString($env:POSTGRES_DB)
    $env:PG_DSN = "postgresql://$($user):$($password)@127.0.0.1:5433/$($database)"
}

if (-not $env:MINIO_ENDPOINT) { $env:MINIO_ENDPOINT = '127.0.0.1:9000' }
if (-not $env:MINIO_BUCKET) { $env:MINIO_BUCKET = 'contracts' }
if (-not $env:MINIO_REGION) { $env:MINIO_REGION = 'us-east-1' }

if (-not $env:PLATFORM_JWT_SECRET) {
    $bytes = New-Object byte[] 48
    $random = [Security.Cryptography.RandomNumberGenerator]::Create()
    try { $random.GetBytes($bytes) } finally { $random.Dispose() }
    $env:PLATFORM_JWT_SECRET = [Convert]::ToBase64String($bytes).TrimEnd('=').Replace('+', '-').Replace('/', '_')
}
