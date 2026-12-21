---
name: release-promotion
description: Promote a release in order develop -> staging -> main, with tests, a tag and rollback.
---
# Release Promotion

1. Make sure `develop` is green and the full tests passed (`run-full-test-suite`).
2. Open a PR `develop -> staging`. Wait for green checks -> merge -> automatic deploy to Staging.
3. On staging: smoke + UAT + full non-functional tests. Save a report.
4. Only if everything is green: PR `staging -> main` (explicit user approval - production).
5. After merge: confirm the deploy, smoke in production, watch the metrics for 30 minutes.
6. SemVer tag + CHANGELOG + GitHub Release.
7. Failure at any step: roll back to the previous version on Railway, open an incident (`incident-response`). Never skip staging.
