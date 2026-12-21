---
name: incident-response
description: Respond to a production outage or breach - rollback, communication, postmortem.
---
# Incident Response

1. Identify severity (SEV1-3) and confirm.
2. **Stop the damage:** roll back to the previous version on Railway, or turn the feature flag off.
3. Security breach: rotate secrets, disconnect accounts, preserve logs; check reporting duties (Privacy Protection Law/GDPR - 72 hours).
4. Update the user. 5. Fix through the full flow (failing test -> fix -> develop -> staging -> main).
6. Blameless postmortem: timeline, root cause, preventive actions; update tests/alerts/runbook.
