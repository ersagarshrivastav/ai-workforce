# AI Workforce — Antigravity Project Context

This repository defines a multi-business AI workforce. Google Antigravity is the primary local development and agent-authoring environment. A separate Python orchestration service is intended to run durable workflows in the cloud.

## Owner decisions
- Scope: multiple businesses and personal projects.
- Autonomy: mixed.
- Runtime: local development plus cloud-hosted operations.
- First milestone: implement and validate the complete organisational foundation.

## Architecture boundaries
1. Antigravity custom agents and skills define specialist behaviour and assist development.
2. The orchestration service owns durable task state, schedules, retries, audit events and approval gates.
3. PostgreSQL is the source of truth for runtime state.
4. n8n or explicit connector services handle integrations and external side effects.
5. Git stores versioned configuration and code, not runtime secrets or private business data.

## Development expectations
- Follow `AGENTS.md` and `.agents/rules/`.
- Read `docs/ARCHITECTURE.md` before changing boundaries.
- Read `docs/SECURITY.md` before adding tools or integrations.
- Keep provider-specific code behind interfaces.
- Add tests for policy, task transitions and API changes.
- Keep external side effects disabled until the owner configures and tests them.
