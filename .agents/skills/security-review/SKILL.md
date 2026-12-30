---
name: security-review
description: Review architecture, code and integrations for security risks Use when
  assessing code, architecture, dependencies, permissions, secrets, or deployment
  risks.
---

# Security Review

## Purpose
Review architecture, code and integrations for security risks.

## Procedure
1. Identify assets, trust boundaries and threat actors.
2. Review authentication, authorisation and secrets.
3. Assess injection, SSRF, data leakage and unsafe execution risks.
4. Check least privilege and auditability.
5. Prioritise mitigations by severity.
6. Do not run tests against systems without authorisation.

## Output expectations
- State the task ID and status.
- Provide the requested deliverable.
- Cite evidence or identify the absence of evidence.
- List assumptions, limitations and blockers.
- State checks actually performed.
- Recommend the next handoff when relevant.

## Safety
Follow `AGENTS.md` and `.agents/rules/`. This skill does not grant new tools, permissions or authority.
