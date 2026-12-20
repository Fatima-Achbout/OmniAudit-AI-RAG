"""Exécuté en lecture seule avec le Python de doc_service."""

import json
import re
from pathlib import Path

from doc_service.app.pipeline import run_pipeline


def cases():
    root = Path("doc_service/data")
    sample = (root / "samples/invoice_002.pdf").read_bytes()
    demo = (root / "demo/demo_invoice.pdf").read_bytes()
    # Isoler en mémoire un fragment de tableau sans en-tête. Les offsets
    # de la table xref du PDF synthétique restent inchangés.
    fragment = re.sub(
        rb"/Contents\[.*?\]",
        lambda match: (
            b"/Contents[25 0 R 26 0 R 27 0 R 28 0 R 29 0 R 30 0 R 31 0 R 32 0 R 33 0 R]".ljust(
                len(match[0])
            )
        ),
        demo,
    )
    return [
        run_pipeline(data, "cas").result.model_dump(mode="json")
        for data in (sample, fragment, demo)
    ]


if __name__ == "__main__":
    print(json.dumps(cases()))
