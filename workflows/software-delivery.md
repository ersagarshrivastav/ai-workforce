# Software Delivery

## Trigger
Approved issue or development request

## Workflow
1. `technology-director` clarifies requirements.
2. `technology-director` proposes design and trade-offs.
3. `developer` implements in an isolated branch/worktree.
4. `tester` runs automated and manual checks.
5. `code-reviewer` reviews diff independently.
6. `security-reviewer` checks material risks.
7. Owner approves production deployment.
8. Deployment connector executes approved release and records result.

## Expected outputs
Requirements, design note, code diff, test report, review report and deployment plan.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the `chief-of-staff`.
- Retries are bounded and must be safe/idempotent.
- Production deploy and destructive migrations require approval.
- The orchestration service is the source of truth for execution state.

## Agent roster
- `technology-director`
- `developer`
- `tester`
- `code-reviewer`
- `security-reviewer`
- `chief-of-staff`
