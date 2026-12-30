# YouTube Content Production

## Trigger
Approved content calendar item

## Workflow
1. `content-director` creates a brief.
2. `market-researcher` gathers audience/topic evidence.
3. `fact-checker` verifies factual claims.
4. `scriptwriter` creates script and metadata draft.
5. `creative-producer` creates thumbnail and visual briefs.
6. `deliverable-reviewer` reviews accuracy, originality, brand and completeness.
7. Owner approves the complete package.
8. Only an explicitly configured publisher may schedule or publish after approval.

## Expected outputs
Approved script, title options, description, source notes, thumbnail brief and production checklist.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the `chief-of-staff`.
- Retries are bounded and must be safe/idempotent.
- Publishing and public scheduling require exact owner approval.
- The orchestration service is the source of truth for execution state.

## Agent roster
- `content-director`
- `market-researcher`
- `fact-checker`
- `scriptwriter`
- `creative-producer`
- `deliverable-reviewer`
- `chief-of-staff`
