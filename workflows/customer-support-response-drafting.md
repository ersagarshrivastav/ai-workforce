# Customer Support Response Drafting

## Trigger
Owner request or an authorised support case supplied through an approved internal source.

## Workflow
1. `operations-director` confirms the case context, business profile and applicable support policy.
2. `customer-support-drafter` reviews only the minimum necessary case facts and drafts a response.
3. `deliverable-reviewer` checks accuracy, tone, privacy and policy alignment.
4. `chief-of-staff` escalates exceptions or missing policy to the owner.
5. The owner or authorised human support operator sends the response through the approved support system.

## Expected outputs
Draft response, case-fact summary, policy references, unresolved questions and review status.

## Controls
- Do not invent customer history, policy terms, eligibility or resolution status.
- Do not issue refunds, credits, cancellations, account changes or commitments.
- Minimise personal data in prompts and outputs; redact unnecessary identifiers.
- Sending externally requires explicit approval of the recipient and exact message.
- Escalate safety, legal, security, billing or sensitive-data cases to a human.
- The orchestration service is the source of truth for execution state once implemented.

## Agent roster
- `operations-director`
- `customer-support-drafter`
- `deliverable-reviewer`
- `chief-of-staff`
