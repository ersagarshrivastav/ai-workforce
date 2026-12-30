# Lead Research and Outreach

## Trigger
Owner-approved campaign brief

## Workflow
1. `marketing-director` defines ideal customer profile and lawful source criteria.
2. `market-researcher` identifies public/authorised prospects.
3. `business-analyst` qualifies fit with evidence.
4. `marketing-director` prepares individual relevant drafts.
5. `deliverable-reviewer` checks accuracy, privacy and compliance.
6. Owner approves recipients and exact message.
7. Email connector sends only approved messages and logs provider IDs.

## Expected outputs
Prospect research sheet, qualification rationale and draft emails.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the `chief-of-staff`.
- Retries are bounded and must be safe/idempotent.
- No scraping behind access controls, bulk spam or sending without approval.
- The orchestration service is the source of truth for execution state.

## Agent roster
- `marketing-director`
- `market-researcher`
- `business-analyst`
- `deliverable-reviewer`
- `chief-of-staff`
