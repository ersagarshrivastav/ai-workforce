from __future__ import annotations

import argparse
import csv
import json
import re
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a local, read-only market-intelligence run workspace.")
    parser.add_argument("--business-id", required=True, help="Directory name under businesses/ (not _template).")
    parser.add_argument("--topic", required=True, help="Research question or topic.")
    parser.add_argument("--geography", default="To be specified")
    parser.add_argument("--time-horizon", default="To be specified")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,48}", args.business_id):
        parser.error("business-id must be 2-49 lowercase letters, digits or hyphens")
    business_dir = ROOT / "businesses" / args.business_id
    if args.business_id == "_template" or not business_dir.is_dir():
        parser.error(f"business profile not found: {business_dir}; create and review it before running")
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    run_dir = ROOT / "reports" / "weekly" / args.business_id / stamp
    run_dir.mkdir(parents=True, exist_ok=False)
    now = datetime.now(UTC).isoformat()
    metadata = {"run_id": f"MI-{stamp}", "business_id": args.business_id, "topic": args.topic,
                "geography": args.geography, "time_horizon": args.time_horizon,
                "created_at": now, "execution_mode": "manual_read_only", "external_side_effects": False,
                "status": "brief_created"}
    (run_dir / "run-metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    (run_dir / "brief.md").write_text(
        f"# Research Brief\n\n- Run ID: `{metadata['run_id']}`\n- Business: `{args.business_id}`\n- Topic: {args.topic}\n- Geography: {args.geography}\n- Time horizon: {args.time_horizon}\n- Created: {now}\n- Mode: manual, read-only; no external side effects\n\n## Decision questions\n- To be completed by Chief of Staff\n\n## Scope and exclusions\n- To be completed\n\n## Acceptance criteria\n- Material claims have source IDs.\n- Facts, estimates and hypotheses are separated.\n- Methodology, assumptions and limitations are explicit.\n- Fact-check and QA reviews are recorded.\n", encoding="utf-8")
    (run_dir / "report.md").write_text(
        "# Weekly Market Intelligence Report\n\n## Executive summary\n_To be completed._\n\n## Findings\n_To be completed with source IDs._\n\n## Competitor snapshot\n_To be completed._\n\n## Methodology and assumptions\n_To be completed._\n\n## Conflicting evidence and data gaps\n_To be completed._\n\n## Risks and opportunities\n_To be completed._\n\n## Recommendations and decision questions\n_To be completed._\n\n## Independent fact-check\n_Status: not run._\n\n## QA review\n_Status: not run._\n", encoding="utf-8")
    with (run_dir / "source-register.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["source_id", "claim_or_topic", "url", "publisher", "published_date", "accessed_date", "source_type", "reliability_notes"])
    (run_dir / "qa-checklist.md").write_text(
        "# QA Checklist\n\n- [ ] Scope matches approved brief\n- [ ] Every material claim has source ID(s)\n- [ ] Source register is complete\n- [ ] Facts, estimates and hypotheses are separated\n- [ ] Calculations and units are checked\n- [ ] Contradictory evidence is documented\n- [ ] Limitations and data gaps are explicit\n- [ ] Fact-checker review recorded\n- [ ] QA director review recorded\n- [ ] No external side effects occurred\n", encoding="utf-8")
    print(run_dir.relative_to(ROOT).as_posix())
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
