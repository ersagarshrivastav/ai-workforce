# Instagram Content Production

## Trigger
Approved content calendar item

## Workflow
1. `content-director` defines objective, format and editorial direction.
2. `content-strategist` translates the brief into audience insight, content pillars and angle.
3. `market-researcher` supplies evidence and audience context.
4. `scriptwriter` prepares caption and hook variants.
5. `creative-producer` prepares the visual/reel brief.
6. `social-media-manager` checks channel fit, calendar placement and distribution requirements.
7. `deliverable-reviewer` checks claims, rights, brand and platform fit.
8. Owner approves the package.
9. Configured publisher executes only the approved payload.

## Expected outputs
Caption, creative brief, alt text, hashtags where appropriate and approval record.

## Controls
- Each stage is a tracked task with an owner, status and acceptance criteria.
- Failed or blocked work is surfaced to the `chief-of-staff`.
- Retries are bounded and must be safe/idempotent.
- Posting, messaging and account changes require approval.
- The orchestration service is the source of truth for execution state.

## Agent roster
- `content-director`
- `content-strategist`
- `market-researcher`
- `scriptwriter`
- `creative-producer`
- `social-media-manager`
- `deliverable-reviewer`
- `chief-of-staff`
