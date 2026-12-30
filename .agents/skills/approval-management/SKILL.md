---
name: approval-management
description: Prepare specific, auditable approval requests for consequential actions
  Use when an action requires human approval, exact-payload review, expiry, revocation,
  or audit evidence.
---

# Approval Management

## Purpose
Prepare specific, auditable approval requests for consequential actions.

## Procedure
1. Describe the exact action and business reason.
2. Show exact payload/content and destination.
3. State risks, reversibility and cost.
4. Set a time-limited approval request.
5. Verify approval matches the proposed action.
6. Reject expired, ambiguous or materially changed approvals.
7. Record decision and execution result.

## Output expectations
- State the task ID and status.
- Provide the requested deliverable.
- Cite evidence or identify the absence of evidence.
- List assumptions, limitations and blockers.
- State checks actually performed.
- Recommend the next handoff when relevant.

## Safety
Follow `AGENTS.md` and `.agents/rules/`. This skill does not grant new tools, permissions or authority.
