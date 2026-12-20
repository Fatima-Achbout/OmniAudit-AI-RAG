import sys
from collections import Counter

import pytest

from doc_service.tools import benchmark_ocr, fatura_dev


@pytest.mark.parametrize("value", [None, "", "  "])
@pytest.mark.parametrize(
    "tool, args", [(fatura_dev, ["info"]), (benchmark_ocr, ["--dataset", "fatura"])]
)
def test_fatura_requires_environment(monkeypatch, value, tool, args):
    if value is None:
        monkeypatch.delenv("DOC_SERVICE_FATURA_ROOT", raising=False)
    else:
        monkeypatch.setenv("DOC_SERVICE_FATURA_ROOT", value)
    monkeypatch.setattr(sys, "argv", [tool.__name__, *args])
    with pytest.raises(SystemExit, match="DOC_SERVICE_FATURA_ROOT"):
        tool.main()


def test_fatura_accepts_dataset_or_parent(monkeypatch, tmp_path):
    dataset = tmp_path / "invoices_dataset_final"
    dataset.mkdir()
    for folder in (tmp_path, dataset):
        monkeypatch.setenv("DOC_SERVICE_FATURA_ROOT", str(folder))
        assert fatura_dev.resolve_fatura_root() == dataset


def test_list_models_without_fatura(monkeypatch, capsys):
    monkeypatch.delenv("DOC_SERVICE_FATURA_ROOT", raising=False)
    monkeypatch.setattr(sys, "argv", ["benchmark_ocr", "--list"])
    benchmark_ocr.main()
    assert benchmark_ocr.CANDIDATES[0].model_id in capsys.readouterr().out


def test_report_keeps_development_warning(tmp_path):
    report = tmp_path / "rapport.md"
    fatura_dev._write_latest_markdown(
        md_out=report,
        split="dev",
        doc_count=1,
        types={"invoice": 1},
        seconds=[1.0],
        per_field={},
        total=Counter(correct=1),
        doc_lines=[],
        failures=[],
        timestamp="test",
    )
    assert report.read_text(encoding="utf-8").startswith("# FATURA — données de développement")
