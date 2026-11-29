# Smoke test against a running API (default http://127.0.0.1:8000). Works for local and production profiles.
param([string]$Base = 'http://127.0.0.1:8000', [string]$Id = 'CTR-FR-001', [string]$Sample = 'contract_fr_001.txt', [string]$Supplier = 'SUP-001', [string]$Lang = 'fr')
$h = @{ 'Content-Type' = 'application/json' }
function Post($path, $body) { Invoke-RestMethod -Method Post -Uri "$Base$path" -Headers $h -TimeoutSec 600 -Body $body }
try {
    $i = Post "/contracts/$Id/ingest" (@{ source_type = 'sample'; source_ref = $Sample; supplier_id = $Supplier; language = $Lang } | ConvertTo-Json)
    "INGEST  status=$($i.status) chunks=$($i.chunks_indexed)"
    $s = Post "/contracts/$Id/search" '{"query":"delai de paiement des factures","top_k":3,"mode":"hybrid"}'
    "SEARCH  evidence=$($s.evidence_found)"
    $s.results | ForEach-Object { "         clause=$($_.clause_number) page=$($_.page) vec=$($_.vector_score) kw=$($_.keyword_score) final=$($_.final_score)" }
    $sw = [Diagnostics.Stopwatch]::StartNew()
    $a = Post "/contracts/$Id/ask" '{"question":"Quel est le delai de paiement des factures ?"}'
    "ASK     evidence=$($a.evidence_found) confidence=$($a.confidence) seconds=$([math]::Round($sw.Elapsed.TotalSeconds,1))"
    "         answer: $($a.answer)"
    $a.citations | ForEach-Object { "         cite clause=$($_.clause_number) page=$($_.page) quote=$($_.quote)" }
    "         model_info: $($a.model_info | ConvertTo-Json -Compress)"
    $n = Post "/contracts/$Id/ask" '{"question":"Quelle est la garantie sur les moteurs de vaisseaux spatiaux ?"}'
    "NOANSWER evidence=$($n.evidence_found)"
    $d = Post "/contracts/$Id/analyze" (@{ supplier_id = $Supplier; discrepancies = @(@{ discrepancy_id = 'D-001'; type = 'late_delivery'; description = 'Livraison avec 5 jours de retard'; supplier_id = $Supplier }) } | ConvertTo-Json -Depth 5)
    "ANALYZE status=$($d.items[0].status) human_validation=$($d.items[0].human_validation_required) citations=$(@($d.items[0].citations).Count)"
} catch {
    "ERR: $($_.Exception.Message)"
    if ($_.ErrorDetails) { "     $($_.ErrorDetails.Message)" }
    exit 1
}
