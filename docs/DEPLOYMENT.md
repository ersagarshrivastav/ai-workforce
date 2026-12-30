# Deployment Guide

Cloud deployment is intentionally a later milestone. Do not expose the starter API publicly.

Before production:
1. Implement authentication and role-based authorisation.
2. Add database migrations and encrypted backups.
3. Separate API, scheduler and worker processes.
4. Use a managed secrets service.
5. Put the service behind HTTPS and a reverse proxy/API gateway.
6. Restrict database and worker network access.
7. Add health, readiness, metrics and structured audit logging.
8. Configure backups and prove restore.
9. Add rate limits, quotas, cost controls and alerting.
10. Run security review and owner acceptance tests.

Do not use the sample Docker Compose file as a production deployment manifest.
