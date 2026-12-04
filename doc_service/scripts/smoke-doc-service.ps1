# Smoke test against a running doc_service (default http://127.0.0.1:8001), on the demo set:
# extract the order, the receipt and the invoice, read them back, read their (masked) page text,
# and send one file again. Exit code 1 on the first failure. Works with PowerShell 5.1 (curl.exe
# for the file upload).
#   ... -Async      send through the queue (POST /documents/extract/async) and wait for each
#                   status; the service runs with -Queue and its worker is started
# When the service asks for a key, set DOC_SERVICE_API_KEY in this shell too: it is sent in the
# X-API-Key header (to curl.exe through its input, never on a command line).
param(
    [string]$Base = 'http://127.0.0.1:8001',
    [switch]$Async,
    [int]$WaitSeconds = 120
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$demo = Join-Path $root 'doc_service\data\demo'
$documents = [ordered]@{
    'DEMO-PO-0081'  = 'demo_purchase_order.pdf'
    'DEMO-GRN-0215' = 'demo_goods_received_note.pdf'
    'DEMO-INV-0342' = 'demo_invoice.pdf'
}
$headers = @{}
if ($env:DOC_SERVICE_API_KEY) { $headers['X-API-Key'] = $env:DOC_SERVICE_API_KEY }
$endpoint = if ($Async) { 'documents/extract/async' } else { 'documents/extract' }
$failed = $false

function Upload([string]$Id, [string]$File) {
    $arguments = @('-s', '-w', "`n%{http_code}", '-X', 'POST', "$Base/$endpoint",
        '-F', "file=@$File;type=application/pdf", '-F', "document_id=$Id")
    if ($env:DOC_SERVICE_API_KEY) {
        $out = "X-API-Key: $env:DOC_SERVICE_API_KEY" | & curl.exe @arguments -H '@-'
    } else {
        $out = & curl.exe @arguments
    }
    $lines = $out -split "`n"
    return @{ status = [int]$lines[-1]; body = (($lines[0..($lines.Count - 2)] -join "`n") | ConvertFrom-Json) }
}

function Wait-Status([string]$Id) {
    $deadline = (Get-Date).AddSeconds($WaitSeconds)
    do {
        $state = Invoke-RestMethod "$Base/documents/$Id/status" -Headers $headers -TimeoutSec 30
        if ($state.status -in @('completed', 'failed')) { return $state }
        Start-Sleep -Milliseconds 300
    } while ((Get-Date) -lt $deadline)
    return $state
}

try {
    $h = Invoke-RestMethod "$Base/health" -TimeoutSec 10
    "HEALTH   $($h.status) $($h.service) $($h.version)"
    foreach ($id in $documents.Keys) {
        $sw = [Diagnostics.Stopwatch]::StartNew()
        $r = Upload $id (Join-Path $demo $documents[$id])
        if ($Async) {
            if ($r.status -notin @(200, 202)) { "QUEUE    $id HTTP $($r.status): $($r.body.error_code)"; $failed = $true; continue }
            "QUEUE    $id HTTP $($r.status) $($r.body.status)"
            $state = Wait-Status $id
            if ($state.status -ne 'completed') { "STATUS   $id $($state.status) $($state.error_code)"; $failed = $true; continue }
            $doc = Invoke-RestMethod "$Base/documents/$id" -Headers $headers -TimeoutSec 30
        } else {
            if ($r.status -ne 200) { "EXTRACT  $id HTTP $($r.status): $($r.body.error_code)"; $failed = $true; continue }
            $doc = $r.body
        }
        $ms = $sw.ElapsedMilliseconds
        "EXTRACT  $id type=$($doc.document_type) confidence=$($doc.type_confidence) issues=$(@($doc.issues).Count) lines=$(@($doc.document.lines).Count) $ms ms"
        $again = Invoke-RestMethod "$Base/documents/$id" -Headers $headers -TimeoutSec 30
        if ($again.document_id -ne $id) { "GET      $id returned $($again.document_id)"; $failed = $true }
        $pages = Invoke-RestMethod "$Base/documents/$id/pages" -Headers $headers -TimeoutSec 30
        "PAGES    $id pages=$(@($pages.pages).Count) masked=$($pages.masked)"
    }
    $first = @($documents.Keys)[0]
    $r = Upload $first (Join-Path $demo $documents[$first])
    "AGAIN    $first HTTP $($r.status) (same file, same id: stored result)"
    if ($r.status -ne 200) { $failed = $true }
    $r = Upload $first (Join-Path $demo $documents['DEMO-INV-0342'])
    "CONFLICT $first HTTP $($r.status) $($r.body.error_code) (another file under the same id)"
    if ($r.status -ne 409) { $failed = $true }
} catch {
    "ERR: $($_.Exception.Message)"
    exit 1
}
if ($failed) { exit 1 }
'OK'
