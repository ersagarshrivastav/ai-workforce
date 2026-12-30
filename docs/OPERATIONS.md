# Operations Runbook

## Daily
- Review failed and blocked tasks.
- Review pending approvals and expiry.
- Check provider quota and unusual usage.
- Check integration errors and notifications.

## Weekly
- Review completion rate, QA rejection rate, retries and cost per task.
- Review agent instructions and skill drift.
- Review connected-app permissions.
- Confirm backups completed.

## Incident
1. Pause the affected workflow or integration.
2. Preserve task IDs and relevant audit events.
3. Revoke or rotate credentials if compromise is suspected.
4. Notify the owner.
5. Determine impact and affected data/actions.
6. Restore from known-good state if necessary.
7. Document root cause and corrective actions.
