# E-commerce Opportunity Research

## Trigger
Manual owner request; scheduled execution requires the future orchestration scheduler.

## Workflow
1. `operations-director` defines category and constraints.
2. `ecommerce-researcher` gathers public marketplace and supplier evidence.
3. `market-researcher` estimates demand with transparent assumptions.
4. `business-analyst` compares costs, fulfilment, returns and risks.
5. `growth-analyst` estimates customer acquisition channels and indicative growth economics.
6. `fact-checker` verifies material claims.
7. `deliverable-reviewer` reviews the report.
8. Owner decides whether to proceed.

## Expected outputs
Opportunity report, comparison matrix, assumptions and risk register.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the `chief-of-staff`.
- Retries are bounded and must be safe/idempotent.
- No purchase, listing, supplier commitment or advertising spend.
- The orchestration service is the source of truth for execution state.

## Agent roster
- `operations-director`
- `ecommerce-researcher`
- `market-researcher`
- `business-analyst`
- `growth-analyst`
- `fact-checker`
- `deliverable-reviewer`
