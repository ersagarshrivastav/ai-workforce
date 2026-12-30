# Implementation Plan

## Phase 0 — Account and workstation readiness
- Install Git, Python 3.12+, Docker Desktop and Antigravity.
- Create private GitHub repository.
- Confirm local workspace and Git remote.
**Exit criteria:** clean clone, successful initial commit, no secrets in repository.

## Phase 1 — Configuration foundation
- Validate `AGENTS.md`, `GEMINI.md`, custom agents, skills and rules are discovered.
- Review every agent role and reporting line.
- Review task, result and approval contracts.
**Exit criteria:** discovery report, structure validation and owner-approved policies.

## Phase 2 — First controlled workflow
- Implement weekly market intelligence as a manually triggered workflow.
- Use research -> fact check -> QA -> owner review.
- Store artefacts in a controlled workspace.
**Exit criteria:** complete traceable run; no external side effects.

## Phase 3 — Runtime persistence
- Add database migrations and SQLAlchemy models.
- Implement task CRUD, state transition validation, audit events and approval records.
- Add authentication and authorisation before exposing endpoints.
**Exit criteria:** restart-safe tasks, tests for allowed/forbidden transitions, secure local API.

## Phase 4 — Orchestration
- Add LangGraph or equivalent durable workflow engine after requirements and load are clear.
- Add bounded retries, checkpoints, cancellation and idempotency.
- Add provider-neutral model adapter.
**Exit criteria:** restart/resume test, duplicate-event test, failure recovery test.

## Phase 5 — Integrations
- Add read-only integrations first (Drive/GitHub/analytics).
- Add draft-only email and content integrations.
- Implement approval-bound execution tokens for external side effects.
**Exit criteria:** exact-payload approval test and audit record for every action.

## Phase 6 — Dashboard and notifications
- Build task inbox, approval queue, activity log and business selector.
- Add email or chat notifications without embedding secrets.
**Exit criteria:** owner can inspect and decide without opening the IDE.

## Phase 7 — Cloud deployment
- Deploy API, workers, scheduler, PostgreSQL and object storage.
- Add TLS, backups, secrets manager, monitoring, alerting and restore drills.
**Exit criteria:** tested deployment, recovery, backup restore and access controls.

## Phase 8 — Scale
- Add departments and agents only when supported by workload.
- Measure model usage, cost per completed task, QA rejection rate, latency and failure rate.
- Tune concurrency and model selection.
**Exit criteria:** measured service objectives and operational runbook.
