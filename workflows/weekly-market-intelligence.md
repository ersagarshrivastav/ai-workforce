# Weekly Market Intelligence

## Trigger
Manual owner request only; scheduled execution is not enabled until a durable scheduler is implemented.

## Workflow
1. `chief-of-staff` scopes the brief.
2. `research-director` assigns market and competitor research.
3. `market-researcher` and `competitor-analyst` collect evidence and maintain the source register.
4. `fact-checker` independently checks key claims.
5. `qa-director` reviews completeness and evidence.
6. `chief-of-staff` submits report for owner review.

## Expected outputs
Research report, competitor snapshot, source register and decision questions.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the `chief-of-staff`.
- Retries are bounded and must be safe/idempotent.
- No external publication or outreach.
- The orchestration service is the source of truth for execution state.

## Agent roster
- `chief-of-staff`
- `research-director`
- `market-researcher`
- `competitor-analyst`
- `fact-checker`
- `qa-director`
