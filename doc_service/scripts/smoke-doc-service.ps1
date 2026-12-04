# Smoke test against a running doc_service (default http://127.0.0.1:8001), on the demo set:
# extract the order, the receipt and the invoice, read them back, read their (masked) page text,
# and send one file again. Exit code 1 on the first failure. Works with PowerShell 5.1 (curl.exe
# for the file upload).
param([string]$Base = 'http://127.0.0.1:8001')
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$demo = Join-Path $root 'doc_service\data\demo'
$documents = [ordered]@{
    'DEMO-PO-0081'  = 'demo_purchase_order.pdf'
    'DEMO-GRN-0215' = 'demo_goods_received_note.pdf'
    'DEMO-INV-0342' = 'demo_invoice.pdf'
}
$failed = $false

function Upload([string]$Id, [string]$File) {
    $out = & curl.exe -s -w "`n%{http_code}" -X POST "$Base/documents/extract" `
        -F "file=@$File;type=application/pdf" -F "document_id=$Id"
    $lines = $out -split "`n"
    return @{ status = [int]$lines[-1]; body = (($lines[0..($lines.Count - 2)] -join "`n") | ConvertFrom-Json) }
}

try {
    $h = Invoke-RestMethod "$Base/health" -TimeoutSec 10
    "HEALTH   $($h.status) $($h.service) $($h.version)"
    foreach ($id in $documents.Keys) {
        $sw = [Diagnostics.Stopwatch]::StartNew()
        $r = Upload $id (Join-Path $demo $documents[$id])
        $ms = $sw.ElapsedMilliseconds
        if ($r.status -ne 200) { "EXTRACT  $id HTTP $($r.status): $($r.body.error_code)"; $failed = $true; continue }
        $doc = $r.body
        "EXTRACT  $id type=$($doc.document_type) confidence=$($doc.type_confidence) issues=$(@($doc.issues).Count) lines=$(@($doc.document.lines).Count) $ms ms"
        $again = Invoke-RestMethod "$Base/documents/$id" -TimeoutSec 30
        if ($again.document_id -ne $id) { "GET      $id returned $($again.document_id)"; $failed = $true }
        $pages = Invoke-RestMethod "$Base/documents/$id/pages" -TimeoutSec 30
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
