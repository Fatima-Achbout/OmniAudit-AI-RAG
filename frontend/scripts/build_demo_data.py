"""Générer la démo autonome depuis la racine, sans serveur ni accès réseau."""

import json
import os
import sys
import unicodedata
from decimal import Decimal
from pathlib import Path

import pymupdf
from fastapi.testclient import TestClient

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent
DEMO = ROOT / "doc_service/data/demo"
sys.path.insert(0, str(ROOT))
os.environ["RECON_PROFILE"] = "local"

STATUS = [
    "Écart non justifié détecté",
    "À vérifier",
    "Conforme — à approuver",
    "Écart contractuellement justifié",
]


def simulated():
    """Scénarios fixes. Les montants sont en centimes et les taux en points de base."""
    names = ["Méridien Câbles", "Forges du Rif", "Delta Emballages", "Noria Technique"]
    rows = [
        (0, 1, "medium", 31200, 0, [1, 1, 0]),
        (1, 2, "low", 0, 0, [0, 0, 0]),
        (2, 0, "high", 87550, 150, [2, 0, 1]),
        (3, 3, "low", 8900, 0, [1, 0, 0]),
        (1, 0, "high", 41000, 0, [1, 2, 0]),
        (0, 2, "low", 0, 0, [0, 0, 0]),
        (3, 1, "medium", 19500, 100, [0, 0, 1]),
        (2, 2, "low", 0, 0, [0, 0, 0]),
        (0, 0, "high", 62500, 0, [2, 1, 0]),
        (1, 1, "medium", 14200, 0, [0, 1, 0]),
        (2, 3, "low", 9600, 0, [1, 0, 0]),
        (3, 2, "low", 0, 0, [0, 0, 0]),
    ]
    return [
        {
            "id": f"SIM-{80 - i:04}",
            "date": f"2026-{11 - i // 4:02}-{27 - 6 * (i % 4):02}",
            "supplier": names[n],
            "status": STATUS[s],
            "risk": r,
            "amount": a,
            "penalty": p,
            "types": t,
            "uncertain": (i * 3 + 1) % 7,
            "fields": 90 + i,
            "simulated": True,
        }
        for i, (n, s, r, a, p, t) in enumerate(rows)
    ]


def fields(obj):
    if isinstance(obj, list):
        for item in obj:
            yield from fields(item)
    elif isinstance(obj, dict):
        if "status" in obj and "value" in obj:
            yield obj["status"]
        else:
            for item in obj.values():
                yield from fields(item)


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).split())


def ts_type(node):
    """Convertir le sous-ensemble JSON Schema utilisé par les deux services."""
    if node is True:
        return "unknown"
    if "$ref" in node:
        return node["$ref"].split("/")[-1]
    if "const" in node:
        return json.dumps(node["const"], ensure_ascii=False)
    if "enum" in node:
        return " | ".join(json.dumps(v, ensure_ascii=False) for v in node["enum"])
    for union in ("oneOf", "anyOf"):
        if union in node:
            return " | ".join(ts_type(part) for part in node[union])
    kind = node.get("type")
    if kind == "array":
        if "prefixItems" in node:
            return "[" + ", ".join(map(ts_type, node["prefixItems"])) + "]"
        return f"Array<{ts_type(node['items'])}>"
    if kind == "object":
        if "properties" not in node:
            return "Record<string, " + ts_type(node.get("additionalProperties") or {}) + ">"
        return "{\n" + "".join(
            f"  {key}: {ts_type(value)}\n" for key, value in node["properties"].items()
        ) + "}"
    return {"integer": "number"}.get(kind, kind or "unknown")


def generate_types():
    from reconciliation_service.app.reporting.report_builder import AuditReport

    schemas = {
        "ExtractionResult": json.loads(
            (ROOT / "doc_service/docs/document_schema.json").read_text(encoding="utf8")
        ),
        "AuditReport": AuditReport.model_json_schema(mode="serialization"),
    }
    lines = ["// Généré par build_demo_data.py pour les réponses complètes des services."]
    for name, schema in schemas.items():
        for key, node in {**schema["$defs"], name: schema}.items():
            lines.append(f"export type {key} = {ts_type(node)}")
    (OUT / "src/api/schemas.ts").write_text("\n".join(lines) + "\n", encoding="utf8", newline="\n")


def main():
    from reconciliation_service.app.main import create_app

    docs = {}
    assets = OUT / "public/evidence"
    assets.mkdir(exist_ok=True)
    for key in ("invoice", "purchase_order", "goods_received_note"):
        file = DEMO / f"demo_{key}"
        docs[key] = json.loads(
            file.with_suffix(".result.json").read_text(encoding="utf8")
        )
        assert docs[key]["document_type"] == key
        with pymupdf.open(file.with_suffix(".pdf")) as pdf:
            for page in pdf:
                page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5)).save(
                    assets / f"{key}-{page.number + 1}.png"
                )


    po = docs["purchase_order"]
    invoice = docs["invoice"]["document"]
    payload = {
        "dossier_id": po["document"]["po_number"]["value"],
        "purchase_order": po,
        "goods_received_notes": [docs["goods_received_note"]],
        "invoices": [docs["invoice"]],
    }
    with TestClient(create_app()) as client:
        response = client.post("/reconcile", json=payload)
        response.raise_for_status()
        report = response.json()
    findings = report["findings"]
    assert [f["type"] for f in findings] == [
        "price_variance",
        "quantity_over_po",
        "late_delivery",
    ]
    assert report["contract_id"] == "CTR-FR-001"
    with pymupdf.open(
        ROOT / "rag_service/data/samples/pdf/contract_fr_001.pdf"
    ) as contract:
        for citation in report["evidence"]["contract_citations"]:
            page = contract[citation["page"] - 1]
            assert normalize(citation["quote"]) in normalize(page.get_text())

    statuses = list(fields([d["document"] for d in docs.values()]))
    impact = sum(Decimal(f["deltas"].get("line_amount_impact", "0")) for f in findings)
    penalty = report["contract_penalties"][findings[2]["discrepancy_id"]]
    demo = {
        "id": report["dossier_id"],
        "date": invoice["invoice_date"]["value"],
        "supplier": report["supplier_name"],
        "status": report["functional_status"],
        "risk": report["risk_level"],
        "amount": int(impact * 100),
        "types": [1, 1, 1],
        "penalty": int(Decimal(penalty["computed_penalty_percent"]) * 100),
        "uncertain": statuses.count("uncertain"),
        "fields": len(statuses),
        "simulated": False,
    }
    data = {
        "docs": docs,
        "report": report,
        "rows": [demo, *simulated()],
        "statuses": STATUS,
    }
    text = json.dumps(data, ensure_ascii=False, indent=2)
    target = OUT / "src/data/demo.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf8", newline="\n")
    generate_types()
    print(response.status_code, demo, "12 simulations, citations vérifiées")


if __name__ == "__main__":
    main()
