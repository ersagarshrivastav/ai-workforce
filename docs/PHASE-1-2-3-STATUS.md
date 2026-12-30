# Foundation hardening status (v0.2)

This update repairs the audited configuration and hardens the development scaffold. It does **not** implement the durable orchestration runtime, enforce approval policies in a service, or connect external integrations.

## Completed in this update
- Corrected all rule filenames and added explicit Antigravity rule frontmatter.
- Replaced invalid hooks JSON with `{}` and removed the placeholder MCP server from the active config.
- Promoted `chief-of-staff` to `mainAgent: true`; added explicit agent tool lists, skill dependencies and model tiers.
- Aligned workflow rosters to existing agent IDs.
- Reconciled task/result/approval JSON contracts and autonomy action identifiers.
- Rebuilt catalog files as actual Markdown tables.
- Strengthened repository validation, Python packaging, CI, Docker and local environment defaults.
- Added a manual, read-only weekly market-intelligence runbook and local run-workspace generator.

## Explicitly not implemented
- Persistent task state, SQLAlchemy models, Alembic migrations, task APIs or workflow execution engine.
- Runtime policy enforcement, approval token validation, authentication/RBAC or audit event persistence.
- Scheduled execution, cloud workers, external connectors, publishing, messaging or payment actions.
- Automatic Antigravity discovery verification on every supported desktop/CLI build.

## Security posture
External side effects remain disabled. The API is a health/readiness scaffold only. The weekly market-intelligence generator creates local templates; it does not browse, scrape, research, or invoke agents.
