# Weekly Market Intelligence — Controlled Runbook

**Execution mode:** Manual invocation only. Read-only research. No scheduling, publishing, outreach, account access, purchases, or external writes.

## Required inputs
- `business_id` matching a populated directory under `businesses/`.
- Research question, geography, segment, and time horizon.
- Source constraints and any owner-provided documents.
- Due date and acceptance criteria.

## Agent sequence
1. `chief-of-staff`: validate the brief, create task IDs, and delegate bounded work.
2. `research-director`: define research method and divide market/competitor tracks.
3. `market-researcher`: collect market, customer, category and demand evidence.
4. `competitor-analyst`: collect competitor positioning, offer, pricing and channel evidence.
5. `fact-checker`: independently verify material claims and calculations.
6. `qa-director`: check completeness, evidence traceability, limitations and acceptance criteria.
7. `chief-of-staff`: consolidate the final owner-facing report and explicitly request owner review.

## Antigravity invocation prompt

After creating the run folder and completing `brief.md`, give the Chief of Staff this prompt (replace the path):

```text
Run the Weekly Market Intelligence workflow for the business and research brief in: <RUN_FOLDER_PATH>

Operate in manual, read-only mode. Follow workflows/runbooks/weekly-market-intelligence-runbook.md exactly. Use only the agents listed in workflows/weekly-market-intelligence.md. Delegate market and competitor research as separate bounded tasks. Record every source in source-register.csv and cite source IDs in report.md. Separate facts, estimates, calculations and hypotheses. Have fact-checker independently verify material claims, then have qa-director review the completed deliverable.

Do not publish, send messages, contact prospects, log into accounts, purchase data, make payments, change settings, or write to external systems. Do not access restricted sources or collect unnecessary personal data. If a required input or permission is missing, stop and mark the task blocked rather than guessing.

Return the completed report path, source register, fact-check findings, QA checklist, limitations and any blockers. Do not claim that a review or check happened unless the assigned agent actually performed it.
```

## Evidence rules
- Maintain a source register with URL, publisher, publication date, access date, source type, claim supported, and reliability notes.
- Every material factual claim in the report must reference one or more source IDs.
- Separate observed facts, third-party estimates, calculations, and hypotheses.
- Record conflicting evidence and explain how it was handled.
- Do not fabricate unavailable metrics; mark them `not found` or `not independently verified`.

## Output structure
Create a run folder using `python scripts/new_market_intelligence_run.py --business-id <id> --topic "<topic>"`.
Complete `brief.md`, `report.md`, and `source-register.csv` in that folder. Include a QA checklist and a `run-metadata.json` file. Keep outputs local and private; generated reports are git-ignored.

## Acceptance criteria
- Brief contains scope, constraints, business context and decision questions.
- Report answers the research question and distinguishes facts, estimates and hypotheses.
- All material claims have source IDs; source register entries are traceable.
- Methodology, assumptions, limitations, conflicting evidence and data gaps are explicit.
- Fact-checker and QA director provide separate review results.
- No external side effect was attempted. Owner approval is not a substitute for missing evidence.

## Stop conditions
Stop and return `blocked` if business context, scope, lawful source access, or essential inputs are missing. Stop if a requested step requires credentials, scraping behind access controls, external writes, personal-data enrichment, or spend.
