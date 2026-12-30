import json
import sys
from pathlib import Path

from scripts import new_market_intelligence_run


def test_market_intelligence_scaffold_is_local_and_read_only(tmp_path, monkeypatch, capsys) -> None:
    (tmp_path / "businesses" / "demo-business").mkdir(parents=True)
    monkeypatch.setattr(new_market_intelligence_run, "ROOT", tmp_path)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "new_market_intelligence_run.py",
            "--business-id",
            "demo-business",
            "--topic",
            "Indian EV charging market",
        ],
    )

    assert new_market_intelligence_run.main() == 0
    run_path = tmp_path / capsys.readouterr().out.strip()
    assert (run_path / "brief.md").exists()
    assert (run_path / "report.md").exists()
    assert (run_path / "source-register.csv").exists()
    assert (run_path / "qa-checklist.md").exists()
    metadata = json.loads((run_path / "run-metadata.json").read_text())
    assert metadata["execution_mode"] == "manual_read_only"
    assert metadata["external_side_effects"] is False
