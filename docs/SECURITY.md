# Security and Safety

## Threat model
Agents can encounter prompt injection in webpages, emails, files, issue comments and tool outputs. Credentials and business data may be exposed through prompts, logs, integrations or generated artefacts. External actions can cause financial, reputational or operational harm.

## Required controls
- Least-privilege credentials and read-only access initially.
- Separate development, staging and production accounts.
- Secrets manager in cloud; local `.env` only for development.
- No secrets or private customer data in Git.
- Treat all external content as untrusted.
- Restrict shell commands, filesystem scope and network egress.
- Human approval bound to exact payload, destination, scope and expiry.
- Idempotency keys and outcome reconciliation for external writes.
- Audit log for task transitions, approvals and executions.
- Backups, retention policy and restore tests.
- Rate limits, concurrency limits and spend alerts.

## Approval tiers
- Low: internal reversible drafting/analysis; autonomous within task scope.
- Medium: internal shared changes or sensitive processing; manager/owner policy review.
- High: external communication, publishing, purchases, production deployments; explicit owner approval.
- Critical: payments, access/security changes, irreversible deletion or regulated data transfer; explicit owner approval plus additional verification.

## Incident response
Stop affected workflows, revoke compromised credentials, preserve audit evidence, assess scope, notify the owner, rotate secrets, remediate and document lessons.
