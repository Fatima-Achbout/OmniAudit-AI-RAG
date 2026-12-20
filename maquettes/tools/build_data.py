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


def main():
    from reconciliation_service.app.main import create_app

    docs = {}
    assets = OUT / "assets"
    assets.mkdir(exist_ok=True)
    for key in ("invoice", "purchase_order", "goods_received_note"):
        file = DEMO / f"demo_{key}"
        docs[key] = json.loads(
            file.with_suffix(".result.json").read_text(encoding="utf8")
        )
        assert docs[key]["document_type"] == key
        with pymupdf.open(file.with_suffix(".pdf")) as pdf:
            pdf[0].get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5)).save(
                assets / f"{key}.png"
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
    (OUT / "data.js").write_text(
        f"const DATA = {text};\n", encoding="utf8", newline="\n"
    )
    print(response.status_code, demo, "12 simulations, 3 PNG, 4 citations vérifiées")


if __name__ == "__main__":
    main()
