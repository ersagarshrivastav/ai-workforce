# Architecture

## Design
A monorepo with two layers:
1. **Agent configuration layer**: Antigravity-discovered rules, custom subagents, skills, MCP templates and hooks. This layer is versioned in Git.
2. **Runtime layer**: a separately deployed orchestration service that owns durable task state, workflow execution, approvals, retries, audit events and integrations.

## Runtime flow
Trigger -> workflow definition -> orchestrator -> specialist agent/model adapter -> QA -> approval checkpoint -> authorised connector -> audit event.

## Source of truth
- Git: code, policies, agent definitions, skills and workflow specifications.
- PostgreSQL: runtime tasks, workflow checkpoints, approval records and audit events.
- Object storage / Drive: deliverables and large artefacts.
- Secret manager: credentials and tokens.

## Important distinction
An Antigravity subagent is a delegated assistant within an agent session. It is not by itself a continuously running employee or durable service. Cloud autonomy requires deployed workers, scheduler, database, credentials, integrations, monitoring and operational ownership.

## Initial scaling
Start with a maximum of three parallel specialist workers. Increase only after measuring quality, cost, latency and failure rates.
