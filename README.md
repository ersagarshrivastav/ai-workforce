# AI Workforce

A private, multi-business AI operating system built around Google Antigravity for agent authoring and development, with a separately deployable orchestration service for durable background execution.

## Architecture decisions
- Scope: multiple businesses and projects under one owner.
- Autonomy: mixed; routine low-risk work may run autonomously, consequential external actions require approval.
- Runtime: local development, cloud execution.
- Initial goal: establish the full organisational foundation before enabling real-world actions.

## Important
This repository is a production-minded starter scaffold, not a turnkey autonomous business. Agent definitions do not themselves provide runtime scheduling, persistent memory, credentials, external integrations, or publishing permissions. Those capabilities require the orchestration service, database, deployed workers, and separately configured integrations.

## Quick start
See [docs/SETUP.md](docs/SETUP.md), then [docs/IMPLEMENTATION-PLAN.md](docs/IMPLEMENTATION-PLAN.md).

## Safety defaults
All external side effects are disabled by default. Publishing, sending messages, purchases, payments, production deployments, destructive operations, and changes to account/security settings require explicit approval and a separately enabled integration policy.

## Repository map
- `.agents/`: Antigravity agents, skills, rules, hooks and an empty MCP config plus reviewed example template.
- `orchestration/`: runtime design, contracts and policy.
- `workflows/`: workflow specifications.
- `businesses/`: business-specific context templates.
- `knowledge/`: reusable knowledge templates.
- `services/api/`: minimal orchestration API scaffold.
- `infra/`: local Docker development stack.
- `scripts/`: setup and validation helpers.
- `docs/`: architecture, setup, security, deployment and operations.


## First controlled workflow
See `workflows/runbooks/weekly-market-intelligence-runbook.md`. It is manually invoked and read-only; the local run generator creates templates but does not execute research.
