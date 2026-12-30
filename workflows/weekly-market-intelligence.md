# Weekly Market Intelligence

## Trigger
Schedule or owner request

## Workflow
1. Chief of Staff scopes the brief.
2. Research Director assigns market and competitor research.
3. Researchers collect evidence and source register.
4. Fact Checker independently checks key claims.
5. QA Director reviews completeness and evidence.
6. Chief of Staff submits report for owner review.

## Expected outputs
Research report, competitor snapshot, source register and decision questions.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the Chief of Staff.
- Retries are bounded and must be safe/idempotent.
- No external publication or outreach.
- The orchestration service is the source of truth for execution state.
