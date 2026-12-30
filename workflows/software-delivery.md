# Software Delivery

## Trigger
Approved issue or development request

## Workflow
1. Technology Director clarifies requirements.
2. Architect proposes design and trade-offs.
3. Developer implements in an isolated branch/worktree.
4. Tester runs automated and manual checks.
5. Code Reviewer reviews diff independently.
6. Security Reviewer checks material risks.
7. Owner approves production deployment.
8. Deployment connector executes approved release and records result.

## Expected outputs
Requirements, design note, code diff, test report, review report and deployment plan.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the Chief of Staff.
- Retries are bounded and must be safe/idempotent.
- Production deploy and destructive migrations require approval.
- The orchestration service is the source of truth for execution state.
